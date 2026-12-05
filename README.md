# FedRAMP 2026 Knowledge Base

A Mintlify site that explains the FedRAMP Consolidated Rules for 2026 and FedRAMP community discussions in plain English for cloud service providers. Mintlify deploys automatically from `main`.

## How it stays current

```
Nightly sync (07:17 UTC, no AI)                Update docs (Claude)
─────────────────────────────                  ─────────────────────
mirror FedRAMP/2026-markdown → upstream/       read the diff + changed discussion records
pull FedRAMP/community → data/discussions/  →  edit rules/, discussions/, changelog.mdx
nothing changed? stop                          check the Mintlify build
changed? open a PR, merge it once CI passes,   open a PR for review (never pushes to main)
  then start Update docs
```

- `.github/workflows/sync.yml` runs nightly, or from **Actions → Nightly sync → Run workflow**. It runs a full discussions rescan on Sundays, or when you tick **Full discussions rescan**. When data changed, it opens an `auto/sync-*` PR as the `sequencer-bot` GitHub App, waits for the PR's CI (`check` and `gitleaks`), and merges it with a merge commit. If CI fails, the PR stays open with a comment saying what failed, and later syncs skip until you merge or close it.
- `.github/workflows/update-docs.yml` is started by the sync. You can also run it from **Actions → Update docs → Run workflow**. Leave the inputs blank to process the latest commit on `main`. Each run uses Claude Sonnet 5.5, capped at 150 turns and $5.

## Layout

| Path | Contents |
| --- | --- |
| `upstream/` | Exact mirror of [FedRAMP/2026-markdown](https://github.com/FedRAMP/2026-markdown). Never edit it by hand. |
| `data/discussions/` | JSON from `scripts/fedramp_discussions_sync.py`. Never edit it by hand. |
| `rules/` | Rule summaries, one page per ruleset |
| `discussions/` | Discussion digests, with FedRAMP staff positions |
| `changelog.mdx` | "What changed" |
| `HOUSE-STYLE.md` | House style and rules for writers and the update agent |
| `CLAUDE.md` | Short agent entry point; points to `HOUSE-STYLE.md` |

`upstream/` and `data/` are excluded from the site by `.mintignore`.

## One-time setup

1. **Add the secret.** In GitHub, go to **Settings → Secrets and variables → Actions → New repository secret**. Set **Name** to `ANTHROPIC_API_KEY` and **Secret** to a key from [console.anthropic.com](https://console.anthropic.com/settings/keys). Update docs uses GitHub's built-in token. The nightly sync also needs the `sequencer-bot` App (see Notes).
2. **Let workflows write and open PRs.** Go to **Settings → Actions → General → Workflow permissions** and select **Read and write permissions**. Then tick **Allow GitHub Actions to create and approve pull requests** and click **Save**.
3. **Connect Mintlify.** In the [Mintlify dashboard](https://dashboard.mintlify.com), install the GitHub app on this repository and set the deploy branch to `main`.
4. **Recommended:** set a monthly spend limit for the API key's workspace in the Anthropic Console.

## Notes

- PRs opened by Update docs don't trigger other GitHub Actions workflows (a GitHub rule for the built-in token). The Update docs workflow runs the Mintlify build check itself and reports the result in the PR.
- `main` takes changes only through a PR, with no bypass actors. The nightly sync opens its PR with the `sequencer-bot` App token (org secret `SEQUENCER_BOT_PRIVATE_KEY`, variable `SEQUENCER_BOT_CLIENT_ID`), so the PR's CI runs and the merge triggers the usual runs on `main`. The App needs Contents and Pull requests write on this repo.
