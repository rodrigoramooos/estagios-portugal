# CLAUDE.md

Context for Claude Code working in this repository.

## What this is

**Estágios Portugal**: a community-maintained list of trainee programmes, internships (estágios profissionais, curriculares, de verão) and graduate programmes in Portugal, for students and recent graduates. The audience is Portuguese students, so **all public-facing text (README, CONTRIBUTING, templates, CI messages) is in European Portuguese (PT-PT)**, not Brazilian Portuguese. Code, comments and commit messages are in English.

The project's main goal is to attract many outside contributors. Every design decision should keep a contribution as easy as possible: one small YAML file, added through the GitHub web editor, with no installs.

## Structure

- `data/programmes/*.yaml`: one file per programme. Filename: `company-slug--programme-slug.yaml` (lowercase, no accents, hyphens).
- `schema/programme.schema.json`: JSON Schema every entry must pass.
- `scripts/validate.py`: validates all entries (schema, filename, dates, duplicate links). Expired deadlines warn; `--strict` makes them fail.
- `scripts/build_readme.py`: regenerates the tables between `<!-- PROGRAMMES:START -->` and `<!-- PROGRAMMES:END -->` in README.md and exports `data/programmes.csv`. `--check` exits 1 if README is stale.
- `.github/workflows/validate.yml`: runs on every PR.
- `.github/workflows/update-readme.yml`: on push to main and daily, rebuilds README and commits as github-actions[bot].
- `templates/programa.yaml`: the copy-paste template contributors use.

## Commands

```bash
pip install -r requirements.txt
python scripts/validate.py
python scripts/build_readme.py
```

Always run both scripts before committing changes to data or scripts.

## Rules for data

- Only facts from the programme's **official page** (company site or its careers portal). Never use job aggregators (Indeed, LinkedIn job posts, Jobleads) as `link`.
- Never invent dates, pay or eligibility. Unknown means `null`.
- `last_verified` is the date the official page was actually checked.
- Programme types: trainee, graduate, estagio-profissional, estagio-curricular, estagio-verao. Areas and audience values are enums in the schema.
- Contributors must not edit README.md by hand; CI regenerates it.

## Repository

- Owner: `rodrigoramooos`, repo: `estagios-portugal`. Placeholders from the starter kit (`OWNER`, `TEU-USERNAME`) have already been replaced.
