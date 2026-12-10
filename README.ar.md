# OneContext - رحلتك كلها مع الـAI في مكان واحد

سكيلز لـClaude بتصدّر اللي المساعد يقدر يوصله عنك (البروفايل، المهارات، المشاريع، الناس، التفضيلات، القرارات، الأهداف، اللينكات)
في ZIP واحد (JSON + Markdown)، وبترجّعه تاني، ولو المنصة فيها أداة ذاكرة بتحفظ المعلومات **المؤكدة** بس في الذاكرة عن طريق خطة مفلترة.

[English README](README.md)

## التلات سكيلز

| الأمر | الفولدر | بيعمل إيه |
|---|---|---|
| `/onecontext` | `dist/onecontext` | المدخل الذكي: بيختار export أو import أو update. وتقدر تحدد: `/onecontext export` أو `/onecontext import` أو `/onecontext update`. |
| `/onecontext-export` | `dist/onecontext-export` | بيعمل export دايماً، ولو فيه ZIP قديم يبقى update. |
| `/onecontext-import` | `dist/onecontext-import` | بيعمل import دايماً، وبعدها بيعرض حفظ المعلومات المؤكدة في الذاكرة. |

## التثبيت

- **Claude.ai:** ارفع كل ملف `.skill` لوحده من Settings > Capabilities > Skills. الرفعة الواحدة = سكيل واحد.
  ما ترفعش `onecontext-suite-*.zip` نفسه، فكّه وارفع التلات ملفات اللي جواه.
- **Claude Code:** انسخ الفولدرات لـ`~/.claude/skills/` أو `.claude/skills/`.
- لازم تكون ميزة تنفيذ الكود وإنشاء الملفات شغالة.

## التطوير

عدّل في `src/` و`variants/` بس، مش في `dist/`:

```bash
python src/tests/run_tests.py   # 27 اختبار
python build_suite.py           # بيعيد بناء dist/
```

التفاصيل الكاملة (حدود الذاكرة، الفئات الممنوعة، الحدود المعروفة) في [README.md](README.md) وفي `src/docs/` و`src/references/memory-sync.md`.
