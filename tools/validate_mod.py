#!/usr/bin/env python3
"""Validate Victoria 3 mod files for UTF-8 BOM, JSON schema, balanced braces, and vanilla path parity."""

import json
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOD_ROOT = os.path.join(REPO_ROOT, "mod")
VANILLA_GAME = "/home/ismael/.steam/steam/steamapps/common/Victoria 3/game"
UTF8_BOM = b"\xef\xbb\xbf"


def strip_pdx_comments(text: str) -> str:
    out_lines = []
    for line in text.splitlines():
        in_q = False
        esc = False
        cut = len(line)
        for i, ch in enumerate(line):
            if esc:
                esc = False
                continue
            if ch == "\\" and in_q:
                esc = True
                continue
            if ch == '"':
                in_q = not in_q
            elif ch == "#" and not in_q:
                cut = i
                break
        out_lines.append(line[:cut])
    return "\n".join(out_lines)


def check_balanced(text: str, pairs: list[tuple[str, str]]) -> list[str]:
    errs = []
    for o, c in pairs:
        diff = text.count(o) - text.count(c)
        if diff != 0:
            errs.append(f"unbalanced {o}{c} (diff={diff:+d})")
    return errs


def main() -> int:
    errors = []
    checked = 0

    meta_path = os.path.join(MOD_ROOT, ".metadata", "metadata.json")
    if not os.path.isfile(meta_path):
        errors.append("Missing mod/.metadata/metadata.json")
    else:
        raw = open(meta_path, "rb").read()
        if raw.startswith(UTF8_BOM):
            errors.append("metadata.json must NOT have UTF-8 BOM")
        try:
            meta = json.loads(raw.decode("utf-8"))
            for key in ("name", "id", "version", "supported_game_version", "tags", "game_custom_data"):
                if key not in meta:
                    errors.append(f"metadata.json missing required key: {key}")
        except Exception as exc:
            errors.append(f"metadata.json invalid JSON: {exc}")
        checked += 1

    for root, _, files in os.walk(MOD_ROOT):
        for fname in sorted(files):
            full = os.path.join(root, fname)
            rel = os.path.relpath(full, MOD_ROOT)
            if rel == os.path.join(".metadata", "metadata.json"):
                continue

            raw = open(full, "rb").read()
            checked += 1

            if fname.endswith((".txt", ".gui")):
                if not raw.startswith(UTF8_BOM):
                    errors.append(f"{rel}: missing UTF-8 BOM")
                try:
                    text = raw.decode("utf-8-sig")
                except UnicodeDecodeError as exc:
                    errors.append(f"{rel}: invalid UTF-8 ({exc})")
                    continue
                clean = strip_pdx_comments(text)
                for e in check_balanced(clean, [("{", "}")]):
                    errors.append(f"{rel}: {e}")

                # Check vanilla path parity (except partial 99_* defines)
                if not (rel.startswith(os.path.join("common", "defines")) and fname.startswith("99_")):
                    vanilla_match = os.path.join(VANILLA_GAME, rel)
                    if not os.path.isfile(vanilla_match):
                        errors.append(f"{rel}: no matching vanilla file at {vanilla_match}")

            elif fname.endswith(".shader"):
                if raw.startswith(UTF8_BOM):
                    errors.append(f"{rel}: shader should NOT have UTF-8 BOM")
                try:
                    text = raw.decode("utf-8")
                except UnicodeDecodeError as exc:
                    errors.append(f"{rel}: invalid UTF-8 ({exc})")
                    continue
                # Strip // comments
                lines = [ln.split("//", 1)[0] for ln in text.splitlines()]
                clean = "\n".join(lines)
                for e in check_balanced(clean, [("{", "}"), ("[", "]"), ("(", ")")]):
                    errors.append(f"{rel}: {e}")
                vanilla_match = os.path.join(VANILLA_GAME, rel)
                if not os.path.isfile(vanilla_match):
                    errors.append(f"{rel}: no matching vanilla shader at {vanilla_match}")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s), {checked} files checked):")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"VALIDATION PASSED: {checked} files checked, 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
