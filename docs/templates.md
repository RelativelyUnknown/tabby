# Page skeletons

Five to eight headings each; fill from the code, then delete any heading with nothing under it. Runbook, ADR, troubleshooting and CONTRIBUTING are in [project-docs.md](project-docs.md); README, changelog and release notes in [readme-changelog-commits.md](readme-changelog-commits.md).

## Onboarding

1. **Who this is for** and what they can do by the end (one line each).
2. **Before day one:** accounts and access, with who grants each.
3. **Set up:** numbered commands, each with the output to expect.
4. **First change:** one small real task from branch to merge.
5. **Where things live:** five or fewer directories, one line each.
6. **How we work:** review, CI, release, on-call, as links.
7. **Who to ask** for what.
Must not contain: the whole architecture, history, every tool.

## Postmortem

1. **Summary:** what happened, impact (users, duration, data), in three sentences.
2. **Timeline:** timestamped, factual, no blame; detection to resolution.
3. **Cause:** the chain of conditions, not one person or one line.
4. **What worked and what did not** in detection and response.
5. **Actions:** each with an owner and a date; no action without both.
Must not contain: names as culprits, speculation marked as fact.

## Release notes

1. **Headline:** the one or two changes most users care about.
2. **Breaking changes:** what breaks, who is affected, the migration in before and after code.
3. **New** and **fixed**, one line each with the issue link.
4. **Upgrade:** the command and the supported versions.
5. Link to the full changelog; do not paste it.
