# Push to GitHub

```bash
unzip OneContext-Complete-GitHub.zip && cd onecontext-github
git init -b main
git add .
git commit -m "OneContext 1.1.0: three skills, memory sync, 27 tests"
git remote add origin https://github.com/<your-user>/onecontext.git
git push -u origin main
```

Then, optionally, create a GitHub Release and attach the three files from `releases/` so people can download them directly.

Install on Claude: upload each `.skill` from `releases/` separately (one upload = one skill).
