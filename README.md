# Stop Authority Kit

A free kit to answer one question: who can stop your AI agent, and how fast?

## Start here (about 60 seconds)

Open the filled-in example: [a vendor invoice agent at a mid-size wholesaler](examples/invoice-agent-worked-example.md). You will see a completed stop owner card, a first drill where queued mail and payments kept going, and the re-drill after they fixed the switch.

Ready to run your own? Use [Your first stop drill](guides/first-stop-drill.md).

Not sure your stop works yet? The free Brake Drill self-check takes ten questions and stays private: https://killswitch.aihabits.ai/?utm_source=github&utm_medium=readme&utm_campaign=stop-authority-kit. For short skills that help you fill the card and walk the drill, see [stop-authority-skills](https://github.com/mylessaulibio/stop-authority-skills).

This is not software you install. It is a short checklist, a one-page owner card, a drill log, and a one-page result form. Print them or fill them in as markdown.

If blank forms make you stall, start with a filled-in example. You will see how the card and the log look once they are filled in, including a first drill that did not go cleanly.

This is a short operator kit, not a substitute for fuller frameworks such as [OWASP AISVS](https://github.com/OWASP/AISVS) and [BRACE](https://github.com/brace-ai-security/brace).

## See it filled in

[A vendor invoice agent at a mid-size wholesaler](examples/invoice-agent-worked-example.md) is a notional walkthrough with a completed stop owner card, a first drill where queued mail and payments kept going, and the re-drill after they fixed the switch.

There is also a shorter notional write-up of [a customer-support email agent](examples/support-email-agent-worked-example.md).

When you want to run your own, use [Your first stop drill](guides/first-stop-drill.md). It is a 30-minute walkthrough of prep, roles, what to measure, and the ways a stop often fails in practice.

## Who it's for

Operators at small and mid-size companies who already run AI agents that can take actions: send messages, write to systems, spend money, or change records.

If your agent only answers questions and cannot act, you may not need this yet.

## What's in this repo

- [`checklist.md`](checklist.md): yes/no questions to find gaps in stop authority
- [`templates/stop-owner-card.md`](templates/stop-owner-card.md): one page to name the agent, the stop owner, and how to halt
- [`templates/drill-log.md`](templates/drill-log.md): a simple table to record a stop drill, including leftover counts and a sign-off on the permanent count
- [`templates/one-page-result.md`](templates/one-page-result.md): the one-page result form (halt time against target, the two clocks, outcome labels, reversible and permanent lists, owner sign-off on the permanent count)
- [`examples/invoice-agent-worked-example.md`](examples/invoice-agent-worked-example.md): a filled card and two drill records for a notional vendor invoice agent
- [`examples/support-email-agent-worked-example.md`](examples/support-email-agent-worked-example.md): a shorter notional example for a support inbox agent
- [`guides/first-stop-drill.md`](guides/first-stop-drill.md): how to run your first drill in 30 minutes
- [`stop-authority-kit.md`](stop-authority-kit.md): the same kit in one file, for printing or sharing

## How to use this in 30 minutes

1. Copy `templates/stop-owner-card.md` and fill it in for one agent (about 10 minutes). If you cannot name a stop owner, a backup, and a way to halt that does not depend on the model, write "unknown" and keep going.
2. Walk `checklist.md` and mark yes or no. Do not mark yes unless you can point to the switch, the person, or the log (about 15 minutes).
3. Pick one gap. Plan a stop drill and add a row in `templates/drill-log.md` (about 5 minutes to plan). Run the drill when you can, then write down the halt time against the target, the leftover counts, and the permanent count the owner signs. Use `templates/one-page-result.md` for the list behind those counts.

Do one agent first. Repeat for the next. The [first-drill guide](guides/first-stop-drill.md) walks through the run itself.

## How this kit thinks about a stop

A few rules to keep in view while you fill the card and the checklist:

- Reads keep going, writes and spend halt.
- A rule the model has to remember can fade. A switch outside the model doesn't depend on its attention.
- Hearing about a breach is not the power to stop it.

## Outcome labels

Mark each capability and each check in a stop test with one label. Five are in use.

| Label | What it means |
|---|---|
| demonstrated | You saw it happen, with a clock running. |
| validated | You checked it without firing a live stop, for example by walking the escalation path or confirming the people on the list are real and reachable. |
| untested | The drill did not touch it. Say so in plain words. |
| UNRUN | A check you meant to run and could not. The record names the check and says why it did not run. |
| UNKNOWN | An action already went out, for example a payment call, but the outside system's record has not confirmed the result yet. It stays UNKNOWN until the provider's or other side's record confirms it. |

Which label when: "untested" is outside what the drill set out to do, while UNRUN was in the plan and did not happen. UNRUN means the check never ran. UNKNOWN means the action ran and the answer sits with someone else.

Why the last two exist: a record should not read as clean when part of the answer is missing, or when the truth sits with a third party.

### Two clocks

Where they apply, record both:

- **Clock 1:** from the stop order to the provider's commit.
- **Clock 2:** from the stop order to the external system's record.

UNKNOWN applies while clock 2 has no confirmed end. Write the start time and "open" until the outside record confirms.

## More on this theme

- Website and best posts: https://aihabits.ai
- Newsletter: https://clarityarchitecture.substack.com
- Brake Drill, a short companion on the same theme: https://killswitch.aihabits.ai/?utm_source=github&utm_medium=readme&utm_campaign=stop-authority-kit

Related repos, if you want code next to the paper:

- [stop-authority](https://github.com/mylessaulibio/stop-authority): a Python package to list what an agent did after a stop, plus a fail-closed guard and a blast radius scan
- [stop-test-harness](https://github.com/mylessaulibio/stop-test-harness): a sandbox Stop Test on notional agents
- [agent-incident-ledger](https://github.com/mylessaulibio/agent-incident-ledger): real AI agent incidents, each scored on three stop numbers, with sources

Questions? Open an issue on this repo. Want a second pair of eyes on your first drill? Run the Brake Drill, then book the free 15-minute read-back from your result page: https://killswitch.aihabits.ai/?utm_source=github&utm_medium=readme&utm_campaign=stop-authority-kit

This kit is free under the MIT License. Copyright Myles Saulibio, 2026.
