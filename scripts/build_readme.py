"""Regenerate the programme tables in README.md and export data/programmes.csv.

Usage:
    python scripts/build_readme.py          # rewrite README.md and the CSV
    python scripts/build_readme.py --check  # exit 1 if README.md is out of date
"""
from __future__ import annotations

import csv
import sys

from common import DATA_DIR, ROOT, load_entry, parse_date, programme_files, today

README = ROOT / "README.md"
CSV_PATH = DATA_DIR.parent / "programmes.csv"
START = "<!-- PROGRAMMES:START -->"
END = "<!-- PROGRAMMES:END -->"

TYPE_LABELS = {
    "trainee": "Trainee",
    "graduate": "Graduate",
    "estagio-profissional": "Estágio profissional",
    "estagio-curricular": "Estágio curricular",
    "estagio-verao": "Estágio de verão",
}
AREA_LABELS = {
    "gestao": "Gestão", "financas": "Finanças", "economia": "Economia",
    "marketing": "Marketing", "comercial": "Comercial", "data-analytics": "Data/Analytics",
    "tecnologia": "Tecnologia", "engenharia": "Engenharia", "consultoria": "Consultoria",
    "auditoria": "Auditoria", "rh": "RH", "logistica": "Logística", "operacoes": "Operações",
    "juridico": "Jurídico", "comunicacao": "Comunicação",
    "sustentabilidade": "Sustentabilidade", "varias": "Várias",
}
MONTHS = {
    "janeiro": "jan", "fevereiro": "fev", "marco": "mar", "abril": "abr", "maio": "mai",
    "junho": "jun", "julho": "jul", "agosto": "ago", "setembro": "set", "outubro": "out",
    "novembro": "nov", "dezembro": "dez", "continuo": "contínuo",
}
CSV_FIELDS = [
    "file", "company", "programme", "type", "areas", "locations", "audience",
    "duration_months", "paid", "salary", "opens", "deadline", "typical_opening",
    "status", "link", "last_verified", "added_by",
]


def status_of(entry: dict) -> str:
    opens, deadline = parse_date(entry.get("opens")), parse_date(entry.get("deadline"))
    if deadline and deadline < today():
        return "fechado"
    if deadline and (opens is None or opens <= today()):
        return "aberto"
    if opens and opens > today():
        return "brevemente"
    return "a-confirmar"


def esc(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def row(entry: dict) -> str:
    deadline = entry.get("deadline")
    if deadline:
        when = deadline
    elif entry.get("opens"):
        when = f"abre {entry['opens']}"
    elif entry.get("typical_opening"):
        when = f"costuma abrir: {MONTHS[entry['typical_opening']]}"
    else:
        when = "a confirmar"
    areas = ", ".join(AREA_LABELS.get(a, a) for a in entry["areas"])
    return (
        f"| **{esc(entry['company'])}** | {esc(entry['programme'])} | "
        f"{TYPE_LABELS[entry['type']]} | {esc(areas)} | {esc(', '.join(entry['locations']))} | "
        f"{esc(when)} | [Candidatar]({entry['link']}) |"
    )


def table(entries: list[dict]) -> str:
    if not entries:
        return "_Nenhum programa nesta secção de momento._\n"
    head = (
        "| Empresa | Programa | Tipo | Áreas | Local | Prazo | Link |\n"
        "|---|---|---|---|---|---|---|\n"
    )
    return head + "\n".join(row(e) for e in entries) + "\n"


def build_section(entries: list[dict]) -> str:
    groups = {"aberto": [], "brevemente": [], "a-confirmar": [], "fechado": []}
    for e in entries:
        groups[status_of(e)].append(e)
    groups["aberto"].sort(key=lambda e: (e["deadline"], e["company"].lower()))
    groups["brevemente"].sort(key=lambda e: (e["opens"], e["company"].lower()))
    groups["a-confirmar"].sort(key=lambda e: e["company"].lower())
    groups["fechado"].sort(key=lambda e: e["deadline"], reverse=True)

    total = len(entries)
    companies = len({e["company"] for e in entries})
    parts = [
        START,
        f"**{total} programas de {companies} empresas** · "
        f"{len(groups['aberto'])} com candidaturas abertas · "
        f"atualizado automaticamente a {today().isoformat()}\n",
        "### 🟢 Candidaturas abertas\n",
        table(groups["aberto"]),
        "### 🗓️ Abrem brevemente\n",
        table(groups["brevemente"]),
        "### ❔ Datas a confirmar\n",
        "Programas recorrentes cujas datas desta edição ainda não são conhecidas. "
        "Viste as datas novas? [Atualiza o ficheiro](CONTRIBUTING.md)!\n",
        table(groups["a-confirmar"]),
        "<details>\n<summary>🔴 Fechados recentemente</summary>\n",
        table(groups["fechado"]),
        "</details>",
        END,
    ]
    return "\n".join(parts)


def write_csv(entries: list[dict]) -> None:
    with CSV_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS, lineterminator="\n")
        writer.writeheader()
        for e in sorted(entries, key=lambda e: e["_file"]):
            writer.writerow({
                **{k: e.get(k) for k in CSV_FIELDS},
                "file": e["_file"],
                "areas": ";".join(e["areas"]),
                "locations": ";".join(e["locations"]),
                "audience": ";".join(e["audience"]),
                "status": status_of(e),
            })


def main() -> int:
    # Windows consoles default to cp1252 and crash on emoji; force UTF-8.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    entries = []
    for path in programme_files():
        entry = load_entry(path)
        entry["_file"] = path.name
        entries.append(entry)

    readme = README.read_text(encoding="utf-8").replace("\r\n", "\n")
    if START not in readme or END not in readme:
        print("README.md não tem os marcadores PROGRAMMES:START/END.")
        return 1
    before, rest = readme.split(START, 1)
    _, after = rest.split(END, 1)
    new_readme = before + build_section(entries) + after

    if "--check" in sys.argv:
        if new_readme != readme:
            print("README.md está desatualizado. Corre: python scripts/build_readme.py")
            return 1
        print("README.md está atualizado.")
        return 0

    README.write_text(new_readme, encoding="utf-8", newline="\n")
    write_csv(entries)
    print(f"README.md e {CSV_PATH.relative_to(ROOT)} gerados com {len(entries)} programas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
