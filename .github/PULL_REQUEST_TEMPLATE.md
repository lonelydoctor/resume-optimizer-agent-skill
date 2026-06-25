<!--
Thanks for contributing to resume-optimizer-agent-skill!
Keep PRs focused on a single concern. Docs and code are English-first.
-->

## What this changes

A short description of the change and **why** it's needed.

## Related issue

Closes #<issue-number> <!-- or: relates to #... / N/A -->

## Type of change

- [ ] Bug fix
- [ ] New feature / enhancement
- [ ] Data: resume template (`template-registry*.yaml`)
- [ ] Data: report fixture / example
- [ ] Docs / packaging / CI
- [ ] Refactor (no behavior change)

## Self-test checklist

- [ ] `bash tests/run_all_tests.sh` passes
- [ ] `ruff check .` is clean (at minimum `ruff check --select E9,F63,F7,F82 .`)
- [ ] `python3 scripts/generate_visual_report.py tests/fixtures/sample_diagnosis_en.json ./report.html` works
- [ ] Added/updated tests for the behavior change
- [ ] Updated relevant docs and added a `CHANGELOG.md` entry under *Unreleased* (for user-facing changes)

## Privacy note

- [ ] This PR (including tests/fixtures) contains **no real personal data** — only synthetic samples.

## Anything else

Screenshots, trade-offs, or follow-up work.
