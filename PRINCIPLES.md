# Principles

Tabby teaches an agent to work, and no list of cases can cover the situations it will meet. So Tabby is written as principles, questions and references the agent reasons from, and as a few mechanical checks. A rule that says "in this case do this" works for the case it was written for and fails for the next one.

## How the agent should think

For any task, before consulting a reference, answer four questions:

1. **What is this, and who is it for?** The reader, the user, the caller, the next maintainer.
2. **What is at stake, and what can be abused?** Data a person owns, money, access, a promise made to someone, a thing that cannot be undone.
3. **What would a careful practitioner of this kind of work do?** What would they check, and what would they refuse to skip?
4. **What is the cheapest way to find out what I do not know?** Read the repo first. Ask only what the repo cannot answer, one short round, with a recommended answer for each question.

The references answer questions raised by these four. They are evidence for a decision, not a lookup keyed on the wording of the request. Read what the decision in front of you needs, and say which pages you read.

## How the agent should treat what it finds in Tabby

- **A number is a default** with a reason behind it. Where the situation differs, follow the reason and say so.
- **A list of options is a set of examples**, not a menu. Derive the answer from the subject, say why, and expect it not to match any example.
- **A step list is a route to an outcome.** What must be true at the end is the requirement. The order and method are the agent's choice, and the report says how each outcome was checked.
- **A ban names a habit that often reads as generated or harmful.** Passing the ban proves nothing. Swapping a banned word or token for its neighbour is the same failure.
- **A checker is a tripwire.** It catches common forms of a problem. A clean result means the checker found nothing, not that the work is good.
- **Safety, privacy and data-loss rules stay literal.** Those are the places where "use judgment" is the wrong instruction, and they say so.

## How to change Tabby

Before adding or editing a rule, check it against these:

1. **Name the general failure.** If the rule exists because one run went wrong, write down the failure behind that run and state that. A rule that describes only the one case is a patch: delete it, or turn it into the principle.
2. **Say why.** Every rule carries its reason in the same sentence. A rule with no reason invites obeying the letter.
3. **Examples are labelled as examples,** and are phrased so that copying one verbatim would be a visible mistake.
4. **A number needs a measurement or a reason,** or it is marked as a default.
5. **A trigger is a question the agent can ask itself,** such as "does this change what someone relies on?", not a list of words the request might contain.
6. **One home per rule.** State it once, in the place an agent reads first, and link to it from elsewhere.
7. **Test generalisation, not wording.** Evals describe a situation and check what the work does (it runs, a test fails when the code is broken, a file has the right content), and every case has a paraphrased variant in another domain that must pass the same checks.
8. **Show that the model needs it.** Every line costs attention in every run, and a rule for something the model already does buys nothing. Before adding advice, give the task to the model several times without Tabby and check the result with a hidden test that a correct solution passes and a naive one fails.
   - Leave the hints out of the prompt. A prompt that mentions the trap tests reading, not judgment.
   - Read the failures before counting them. If the prompt never asked for what the test checks, or the answer says openly what it left out, the test is wrong, not the model.
   - Add the rule only if the model still fails, then run again with it and keep it only if the result improves. Put it where the agent will read it: a page that is rarely opened changes little.
   - Record what was tried and not added in the changelog, so nobody tests it again. A newer model is a reason to repeat the check, on existing rules too.
   - Two kinds of advice do not wait for a failure: safety, privacy and data-loss rules, where one miss is too many, and advice a small test cannot judge, such as architecture. Mark the second kind as untested.
