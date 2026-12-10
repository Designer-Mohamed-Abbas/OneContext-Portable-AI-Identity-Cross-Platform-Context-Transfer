#!/usr/bin/env python3
"""Build the OneContext skill suite from src/ + variants/.

Produces dist/<skill>/ (a complete, self-contained skill folder) and dist/<skill>.skill (ZIP) for:
  onecontext          entry command, picks export / update / import itself
  onecontext-export   dedicated export (update when a previous archive is attached)
  onecontext-import   dedicated import + memory sync
Every skill carries the same scripts, so each one works when installed alone.
Usage: python build_suite.py [--out dist]
"""
import argparse
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC, VAR = ROOT / "src", ROOT / "variants"
COPY = ["scripts", "references", "schemas", "templates", "examples", "tests", "docs"]
BODY = {"onecontext": ["export", "import"], "onecontext-export": ["export"], "onecontext-import": ["import"]}


def skill_md(name):
    parts = [(VAR / f"head_{name.replace('onecontext-', '') if name != 'onecontext' else 'onecontext'}.md").read_text(encoding="utf-8")]
    for b in BODY[name]:
        parts.append((VAR / "fragments" / f"{b}.md").read_text(encoding="utf-8"))
    parts.append((VAR / "fragments" / "refmap.md").read_text(encoding="utf-8"))
    return "\n".join(p.rstrip() + "\n" for p in parts)


def build(out):
    out = Path(out)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for name in BODY:
        d = out / name
        for c in COPY:
            shutil.copytree(SRC / c, d / c, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        (d / "SKILL.md").write_text(skill_md(name), encoding="utf-8")
        z = out / f"{name}.skill"
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in sorted(d.rglob("*")):
                if f.is_file():
                    info = zipfile.ZipInfo(f"{name}/{f.relative_to(d).as_posix()}", date_time=(2026, 12, 9, 0, 0, 0))
                    info.compress_type = zipfile.ZIP_DEFLATED
                    info.external_attr = (0o755 if f.suffix == ".py" else 0o644) << 16
                    zf.writestr(info, f.read_bytes())
        print("built", z.name)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "dist"))
    build(ap.parse_args().out)
