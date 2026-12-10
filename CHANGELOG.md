# Changelog

## 1.1.0 - 2026-12-10
- Split into three skills: `/onecontext` (smart entry), `/onecontext-export`, `/onecontext-import`; built from one source by `build_suite.py`.
- Fix: mode detection matched "load" inside "upload" / "download"; now whole words only, explicit sub-commands, earliest keyword wins.
- New: `memory_plan.py` and `references/memory-sync.md` - save confirmed facts to platform memory through a filtered plan
  (confirmed only, never-store categories dropped, sensitive items separate and last, unsafe preferences dropped, dedupe against existing memory).
- New: memory approval modes (`explicit` / `ask` / `off`).
- Tests: 18 -> 27. CI workflow added.

## 1.0.0
- Single `/onecontext` skill: export, update, import.
