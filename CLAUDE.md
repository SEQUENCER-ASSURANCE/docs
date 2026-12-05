# docs

The FedRAMP 2026 knowledge base: a Mintlify site for CSP clients that summarizes the FedRAMP Consolidated Rules for 2026 and FedRAMP staff positions in the community discussions. See README.md.

## Roadmap and process

Read `~/code/sequencer/brain/SDLC.md` (process) and `~/code/sequencer/brain/ROADMAP.md` (priorities) before
proposing or starting work. The rules live there, not here.

## House style

Before writing or editing any page, read `HOUSE-STYLE.md` and follow it exactly. It holds the
non-negotiable content rules, linking, writing style, brand rules, page templates and the
update agent procedure. The nightly Update docs workflow's agent follows it too.

## Repo facts

- Never edit `upstream/` (mirror of FedRAMP/2026-markdown) or `data/` (discussions sync output). Automation overwrites them.
- `scripts/` and `.github/` are for humans only. The update agent never touches them.
- Any new `.md` or `.mdx` file renders on the site unless `.mintignore` lists it. Repo notes go in `README.md` (ignored by Mintlify) or a file listed in `.mintignore`.
- Tests: `python3 -m unittest discover -s tests`. Rules lock check: `python3 scripts/check-rules-sync.py` (CI runs it in `rules-check.yml`).
- Mintlify build check (needs node): `npx --yes mint@4 validate && npx --yes mint@4 broken-links`.
- Workflows and the auto-merge guards: README.md, `.github/workflows/sync.yml` (merges its own data PR once CI passes) and `.github/workflows/update-docs.yml`.

## Agent skills

- Issue tracker: brain's GitHub Issues are the Queue for every Sequencer repo. File Issues for this repo in brain (`gh issue create -R SEQUENCER-ASSURANCE/brain`) with the title prefix `[docs]`. See brain's `docs/agents/issue-tracker.md`.
