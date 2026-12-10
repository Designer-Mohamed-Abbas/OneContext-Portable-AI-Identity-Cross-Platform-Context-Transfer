# OneContext - Your Entire AI Journey. In One Place.

Portable AI identity and context archive for Claude Skills. Export what an assistant can legitimately see about you
(profile, skills, projects, people, preferences, decisions, goals, links) into one ZIP of JSON + Markdown, import it back,
and - when the platform has a memory tool - save your **confirmed** facts to memory through a filtered plan.

Pure Python 3.9+ standard library. No network. 27 tests.

[Arabic README / النسخة العربية](README.ar.md)

## The three skills

| Slash command | Skill folder | Behaviour |
|---|---|---|
| `/onecontext` | `dist/onecontext` | Smart entry: picks export, update or import. Explicit forms: `/onecontext export`, `/onecontext import`, `/onecontext update` (also `تصدير` / `استيراد` / `تحديث`). |
| `/onecontext-export` | `dist/onecontext-export` | Always exports; with a previous ZIP attached it is an update (history kept, change log). |
| `/onecontext-import` | `dist/onecontext-import` | Always imports, then offers to save confirmed facts to memory. |

Each skill folder is self-contained (same scripts), so any one of them works alone.

## Install

**Claude.ai (web / desktop / mobile)** - upload each `.skill` file **separately** in Settings > Capabilities > Skills.
One upload = one skill. A ZIP that contains several skills (or several `.skill` files) is rejected or installs nothing,
so do not upload `onecontext-suite-*.zip`; unzip it and upload the three files inside.

**Claude Code** - copy the folders to `~/.claude/skills/` (personal) or `.claude/skills/` (project):

```bash
cp -r dist/onecontext dist/onecontext-export dist/onecontext-import ~/.claude/skills/
```

Code execution and file creation must be enabled (the skills run Python and return a ZIP).

## Repository layout

```
src/                 single source of truth
  scripts/           build_archive, import_archive, validate_archive, ingest_conversations,
                     detect_mode, memory_plan, onecontext_lib, render
  references/        detailed rules loaded on demand (incl. memory-sync.md)
  schemas/ templates/ examples/ docs/
  tests/             27 tests + report runner
variants/            per-skill heads + shared SKILL.md fragments
build_suite.py       assembles dist/<skill>/ and dist/<skill>.skill from src + variants
dist/                built skills as folders (regenerate with build_suite.py)
releases/            the three ready-to-upload .skill files
CHANGELOG.md  LICENSE (MIT, change if you prefer another)  PUSH_TO_GITHUB.md
.github/workflows/   CI: tests on Python 3.9 and 3.12, build, tests inside each built skill
```

Edit `src/` and `variants/`, never `dist/`. Then:

```bash
python src/tests/run_tests.py     # 27 tests
python build_suite.py             # rebuilds dist/
```

## How the pieces work

- **Mode detection** (`detect_mode.py`): explicit sub-command first, then whole-word keywords (earliest wins, so "upload" and
  "download" never mean "load"), then attachments. The dedicated skills pass `--fixed export|import`.
- **Archive**: one canonical `context.json`; every Markdown / JSON view is generated from it; `metadata.json` holds SHA-256
  checksums; secrets are redacted; sensitive records are flagged; merges never overwrite newer data (old values go to history).
- **Memory sync** (`memory_plan.py`, `references/memory-sync.md`): the script builds a plan, the model executes it with memory tools.
  - CONFIRMED records only, every line `[stated]`; other records are listed so the user can confirm them by id (`--confirm`).
  - Never-store categories are dropped even when confirmed (ID and account numbers, immigration status, caste, the user being a
    minor, sexual history, abuse, self-harm and eating disorders, criminal history).
  - Sensitive records become separate operations, dispatched last, with generic file descriptions (`--skip-sensitive` leaves them out).
  - Preferences that would weaken honesty or safety (flattery, silence about errors, companion personas, ignore-your-rules,
    elevated permissions) are dropped.
  - `--existing` dedupes against current memory and reports single-valued facts that disagree instead of overwriting them.
  - Approval: `explicit` when the user's message asks to save to memory, `off` for "without memory", otherwise ask once.

## Known limits

- Real account exports from live platforms are imitated by fixtures, not tested live.
- Extraction quality (the judgement step done by the model) is not covered by tests; scripts guarantee structure, safety, integrity.
- Never-store and guardrail detection is keyword based: it errs on the side of dropping a harmless line.
- Whether memory writes succeed depends on the platform's memory tool and its sensitive-information settings.
- No license file is included; add the one you want before publishing.

## Development notes

- Python standard library only. Keep it that way: skills run in a sandbox without `pip`.
- Skill frontmatter allows only `name` and `description` (description <= 1024 characters, no angle brackets). `test_27` enforces this.
- Add tests to `src/tests/test_onecontext.py`; `run_tests.py` writes `src/docs/TEST_REPORT.md`.
