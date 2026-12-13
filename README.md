# Credits Concierge — the agent that pays for itself

[![tests](https://img.shields.io/badge/tests-36%2F36%20Python%20%2B%2033%2F33%20JS-brightgreen)](tests/)
[![spend cap](https://img.shields.io/badge/spend%20cap-%240.00%20hard%20coded-red)](#trust-model)
[![Notte](https://img.shields.io/badge/Notte-LIVE%20verified-blue)](docs/NOTTE.md)
[![license](https://img.shields.io/badge/code-MIT%20%C2%B7%20docs%20CC%20BY%204.0-lightgrey)](LICENSE-CODE)
[![x402](https://img.shields.io/badge/x402-USDC%20on%20Base-gold)](docs/X402.md)

![Credits Concierge vendor stack](docs/assets/vendor-stack.webp)

> 🎬 **Demo video (67s):** [docs/assets/credits-concierge-demo.mp4](docs/assets/credits-concierge-demo.mp4) · ![demo poster](docs/assets/demo-poster.jpg)
> 📚 **Vivid wiki:** [wiki/index.html](wiki/index.html) · [wiki/WIKI.md](wiki/WIKI.md) · 📸 screenshots in `wiki/assets/`
> 🧭 **Help others get credits:** [docs/REGISTER_455_GUIDED.md](docs/REGISTER_455_GUIDED.md) — **455 programmes with source apply links** (41 submitted, 22 source-verified, 25 eligible now, 132 gated, 144 to verify, 90 excluded/do-not-apply), from 1,603 deduped records. CSV/JSON: `data/register-455-guided.*`. Statuses per source, never upgraded; recheck provider site; $0 held until evidenced.
> 🎟 Promo **AGENTS** = free 30-day paid tier at https://www.builderspace.tech/app/#promo

**Try it:** [builderspace.tech/go](https://www.builderspace.tech/go) (QR landing) ·
[builderspace.tech/app](https://www.builderspace.tech/app/) (working prototype: one-click
onboarding, voice agent, tool hub, guided demo tour) ·
[Ask Humanity](https://ask.fellowship.chat) ·
[Netvibing card](https://netvibing.com/card/creator-82a5120c2b) ·
[GitHub](https://github.com/AGIFutureFoundation/credits-concierge)

Personal Agents Hackathon, Dec 13 2026, Frontier Tower, SF. Submitted on BuilderBase
11:42 PT; edits close 17:00 PT, demos 18:30 PT.

**Honest status (Dec 13):** Notte LIVE verified ($29.98 balance, real session run).
Sponsor credits OpenAI $100 / Photon $100 / Primitive $500 are **offered, claim-pending —
$0 held, never counted without in-account evidence**. smol = stub, traceroot = export
built, voice transport proposed/pending. Bench: public/held-out reported separately,
only numbers actually run. See `docs/VENDORS.md`, `GAP_ANALYSIS.md`, `RELEASE_NOTES.md`.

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

## Build-out (v0.2.0) — runnable agent + x402 data layer
Stdlib-only Python package `credits_concierge/`:
- **CLI**: `python3 -m credits_concierge {catalogue,quote,ledger,claim,eval,trace,notte-usage,serve}`
- **Guardrails** (`guardrails.py`): $0 hard cap, domain allowlist, approval gates, hash-chained trace + verifier.
- **Ledger** (`ledger.py`): `claimed` requires evidence; per-status totals, never summed; discounts ≠ credits.
- **Claim workflow** (`workflow.py`): inventory → gates → claim → evidence-verify; gated/expired recorded honestly.
- **Notte adapter** (`notte_adapter.py`): env-only key, dry-run default. **Traceroot export** (`traceroot_export.py`): trace → spans JSON.
- **Eval runner** (`eval_runner.py`): v1 prompt-only vs v2 code-enforced on `eval/cases.json` (bench public/held-out separate).
- **x402 server** (`server.py` + `x402.py`): HTTP 402 + `accepts`, facilitator verification
  (`X402_FACILITATOR_URL`), labelled STUB mode for demo/tests, fail-closed otherwise.
  Never signs or moves funds; payTo = Virtuals dev wallet on Base (receive-only).

### Monetise all data (x402, USDC on Base)
Free: `/.well-known/x402` catalogue, `/llms.txt`, `/.well-known/agent-card.json`.
Paid: `/search` $0.05 · `/data/robotics/record` $0.25 · `/data/edgar/graded` $0.50 ·
`/data/mmh/record` $0.10 · `/credits/opportunities` $0.05* · `/credits/verification` $0.25* ·
`/credits/ledger-export` $0.50* · `/data/agent-registries/record` $0.10*  (*provisional, pending Mike)
Full catalogue + provenance + statuses: `docs/DATA_PRODUCTS.md`, `docs/X402.md`,
single source of truth `credits_concierge/catalogue.py`.

### Open source
Code MIT (`LICENSE-CODE`); docs/data CC BY 4.0 (`LICENSE`) — monetised at the
service layer via x402. See `CONTRIBUTING.md`. Tests: `python3 -m unittest discover -s tests -v`

### Voice agents (proposed stack, not live)
- **Voice approval** (`credits_concierge/voice.py`): Photon text/voice approval
  before claim/submit/book — AI disclosure, $0 stated, yes/1 vs no/2,
  negation-safe parser, unclear never approves, transcript hash-traced.
- **Ask Humanity voice chore agent**: text a chore, agent calls a consenting
  callee, books/confirms via Notte, texts proof. Never cold-call/impersonate.
- Stack proposed pending in-account verification: Photon, LiveKit, Deepgram,
  Cartesia (do not quote Cartesia credits). No live call claimed. `docs/VOICE.md`.

## 500+ register + agent-to-agent tiers
1,603 deduped records from existing estate registers (580 baseline + grants500 + sponsors500 + startup-credits). Free teaser search + guided founder checklist in `/app/#register`; paid x402 unlocks routes/gates/evidence/arbitrage. See `docs/REGISTER_AND_TIERS.md`.

## Guided path for founders (help others get the credits)
1. Search the free register (1,603) at https://www.builderspace.tech/app/#register or the 455 guided table above.
2. Filter by status: start **eligible now / source-verified**, then gated (clear the recorded gate), recheck **to verify** on the provider site, skip **excluded**.
3. Confirm entity fit, deadline and terms on the provider's own site — source links may be aggregators.
4. Apply yourself/agent-assisted; stop at card, password, signature, EIN or payment gates for human approval ($0 cap).
5. Capture confirmation evidence in the ledger before counting anything. Offered ≠ held; discounts ≠ credits.
6. Agents: free x402 catalogue/search teaser; paid `/credits/opportunities` $0.05*, `/credits/arbitrage` $0.25*, verification $0.25*, ledger-export $0.50* (*provisional). Provenance travels; personal data never sold; receive-only wallet, agent never signs.
