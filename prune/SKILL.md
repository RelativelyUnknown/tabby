---
name: prune
description: "Use only when the user asks for it: /tabby:prune, 'what can we delete', 'is this over-engineered'. A read-only review of a diff, branch or folder that lists code to remove: single-use abstractions, unused options, dead code and wrappers over the standard library. Changes nothing. Never run it on your own."
disable-model-invocation: true
license: MIT
---

# Prune: a delete list

Read-only. If the target is unclear ("what can we delete?"), propose one first (`../tabby/references/ask.md`): the diff or folder you would read and what you will skip, then go. Name the target (a diff, a branch from its fork point `git merge-base HEAD <default>`, or a folder) and read only that. Apply no edit and stage nothing.

Look for:

- a class with no state and one method, or a base class, factory or registry with one implementation
- an option, flag or parameter no caller sets (`git grep` the call sites)
- dead code: unused functions, imports, branches that cannot be reached
- a wrapper over the standard library or an installed dependency that adds nothing
- speculative generality: hooks, plugin points or configuration nobody asked for
- a dependency imported once for a few lines the standard library covers

For each finding give: file and line, what it is, what deleting it saves, and the risk: **public** (others may import it; deprecate, do not delete), **test seam** (a test or fake uses it), or **safe**. Say how you checked (`git grep`, a run). Rank by lines saved among the safe ones.

Never list for deletion: validation at a trust boundary, error handling that prevents data loss, security checks, accessibility, a `# shortcut:` marker's guard, or behaviour the user asked for. Treat the total as an estimate; every finding is checked before anyone deletes.

End with the list and one line: how many are safe, how many need a decision.
