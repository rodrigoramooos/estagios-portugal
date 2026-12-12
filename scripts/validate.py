"""Validate every programme file in data/programmes/.

Usage:
    python scripts/validate.py            # errors fail, expired deadlines only warn
    python scripts/validate.py --strict   # expired deadlines also fail

Exit code 1 if any error is found.
"""
from __future__ import annotations

import re
import sys

from jsonschema import Draft202012Validator

from common import load_entry, load_schema, parse_date, programme_files, today

FILENAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*--[a-z0-9]+(?:-[a-z0-9]+)*\.yaml$")


def main() -> int:
    # Windows consoles default to cp1252 and crash on emoji; force UTF-8.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    strict = "--strict" in sys.argv
    validator = Draft202012Validator(load_schema())
    files = programme_files()
    errors: list[str] = []
    warnings: list[str] = []
    seen_links: dict[str, str] = {}

    if not files:
        errors.append("Nenhum programa encontrado em data/programmes/.")

    for path in files:
        name = path.name
        if not FILENAME_RE.match(name):
            errors.append(
                f"{name}: nome inválido. Usa 'empresa--programa.yaml' em minúsculas, "
                "sem acentos nem espaços (ex.: galp--generation-galp.yaml)."
            )

        try:
            entry = load_entry(path)
        except Exception as exc:  # malformed YAML
            errors.append(f"{name}: YAML inválido ({exc}).")
            continue

        if not isinstance(entry, dict):
            errors.append(f"{name}: o ficheiro tem de ser um conjunto de campos 'chave: valor'.")
            continue

        for err in sorted(validator.iter_errors(entry), key=lambda e: list(e.path)):
            field = ".".join(str(p) for p in err.path) or "(raiz)"
            errors.append(f"{name}: campo '{field}': {err.message}")

        try:
            opens = parse_date(entry.get("opens"))
            deadline = parse_date(entry.get("deadline"))
            verified = parse_date(entry.get("last_verified"))
        except (TypeError, ValueError):
            errors.append(f"{name}: datas têm de estar no formato AAAA-MM-DD.")
            continue

        if opens and deadline and deadline < opens:
            errors.append(f"{name}: 'deadline' ({deadline}) é anterior a 'opens' ({opens}).")
        if verified and verified > today():
            errors.append(f"{name}: 'last_verified' ({verified}) está no futuro.")
        if deadline and deadline < today():
            msg = f"{name}: prazo já passou ({deadline}). Atualiza as datas ou deixa 'deadline: null'."
            (errors if strict else warnings).append(msg)

        link = (entry.get("link") or "").rstrip("/").lower()
        if link:
            if link in seen_links:
                errors.append(f"{name}: link repetido (já usado em {seen_links[link]}).")
            seen_links[link] = name

    for w in warnings:
        print(f"⚠️  {w}")
    for e in errors:
        print(f"❌ {e}")

    if errors:
        print(f"\n{len(errors)} erro(s) em {len(files)} ficheiro(s).")
        return 1
    print(f"✅ {len(files)} programa(s) válidos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
