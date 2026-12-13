# Credits Concierge — Personal Agents Hackathon, Dec 13 2026
Frontier Tower, SF. Code freeze 17:00 PT, demos 18:30.

## The chore (real, live, unaided)
Every hackathon builder leaves credits on the table. Credits Concierge does the chore end to end:
signs in (human-approved), opens the BuilderBase resources page in a Notte browser, inventories every
sponsor credit (OpenAI $100 / Photon $100 / Primitive $500 per checked-in builder, plus track resources),
claims each legitimately available credit, records codes/expiry in an auditable ledger, and stops at any
card, password-creation, signature, or spend step for human approval. Hard spend cap: **$0.00**.

Why this chore: it is Mike's actual chore today, it finishes live in ~2 minutes, and the guardrails
are the product — an agent that touches accounts and money-shaped things but cannot spend a cent.

## Criteria map
- Real chore 30%: live claim run, no mocks; ledger shows claimed vs gated with confirmations.
- Self-improvement/eval 25%: personal-agent-bench + own before/after eval (eval/); trace-driven fix shown.
- Trust/spending 20%: $0 hard cap in code, domain allowlist, approval gates, hash-chained trace log.
- Stack 15%: runs in smol machine, browser via Notte, traced in Traceroot (replayable).
- Taste/fun 10%: "the agent that pays you back" — ledger reveal + total recovered counter.

## Status honesty
Built: guardrails, ledger, trace log, eval harness, demo script.
Needs Mike: Notte API key via secure entry (never chat), BuilderBase/Google sign-in, check-in confirmation,
smol machine + Traceroot workspace keys, live run. No run is claimed until it happens.
