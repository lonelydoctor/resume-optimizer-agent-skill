---
name: Bug report
about: Report something that is broken or behaves incorrectly
title: "[Bug] <short summary>"
labels: bug
assignees: ''
---

> Thanks for helping improve resume-optimizer-agent-skill. The tool runs **fully locally** — please make sure
> any logs or files you attach contain **no personal data** (real names, phone numbers, etc.).

## What happened

A clear description of the bug.

## Steps to reproduce

1. Command run (e.g. `python3 scripts/generate_visual_report.py tests/fixtures/sample_diagnosis_en.json ./report.html`)
2. Input used (the **synthetic demo data** if possible — please do not paste a real resume)
3. ...

## Expected behavior

What you expected to happen instead.

## Actual behavior / error output

```
<paste the traceback or unexpected output here>
```

## Which entrypoint

- [ ] `scripts/parse_resume.py`
- [ ] `scripts/generate_visual_report.py`
- [ ] `scripts/merge_templates.py`
- [ ] Docs / CI / packaging

## Environment

- OS:
- Python version (`python3 --version`):
- Installed via: `python3 -m pip install -r requirements-dev.txt` / other:

## Additional context

Anything else that helps — screenshots of the generated HTML, command output, or a synthetic diagnosis JSON.
