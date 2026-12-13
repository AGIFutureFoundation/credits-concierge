# Personal Agents Hackathon — Five Win-Capable Ideas, Ranked Honestly
**Sunday Dec 13, 2026 · Frontier Tower, SF · code freeze 17:00 PT · demos 18:30 · held-out bench tasks 15:45 PT**
Written ~11:05 PT. ~6 hours to freeze. Criteria (1–5 each): Real chore end-to-end 30% · Self-improvement & Evaluation 25% · Trust & spending limits 20% · Stack & house rules (smol + Notte + Traceroot) 15% · Taste & fun 10%.

## Ground truth at writing time (no fake runs, no fake credits)
- **Built already:** Credits Concierge scaffold — `src/guardrails.py` ($0.00 hard cap, domain allowlist, approval gates, hash-chained trace log), `src/agent.py` (Notte CLI wiring, env-only keys), eval cases, demo script. Guardrail stops tested. **No live claim run has happened.**
- **Notte:** CLI v0.0.96 installed at `~/workspace/bin/notte`. Stored API key returned **401 Unauthorized** on `GET /usage` — re-entry of the full key via secure entry is pending. No browser session started.
- **Hackathon credits (per checked-in builder, claim required, not yet claimed):** $100 OpenAI API + $100 Photon API + $500 Primitive. Primitive's product surface is **unverified** — confirm at booth/resources before promising any integration. BuilderBase/Google sign-in + check-in confirmation still Mike's steps.
- **smol machines / Traceroot:** no provisioned machine or workspace key confirmed yet. Both are on the critical path for the 15% stack criterion for *every* idea.
- **Existing stack (accurate):** $144,293.98 programme credits / 26 vendors, $0 cash (Tier 1 ledger). Caveats: Amplitude $40k = scholarship plan value, Directus $5,988 = licence valuation, Databricks $400 trial, Cartesia $7,200 flagged — **never quote Cartesia on stage**. Usable anchors: LiveKit $17k incl. partner voice credits (AssemblyAI/Deepgram/Fish/Rime/Inworld/Gradium $1k each, verified, 0% used), PostHog $50k carried, Algolia $10k carried, Sentry $5k sponsored verified, Backblaze B2 $5k verified, Murf $1,510 verified, Neon/TiDB/Airtable $500 each carried.
- **Pending, $0 counted, never demo on them:** E2B $20k (applied Dec 12), AssemblyAI startup programme, OpenAI Researcher Access $1k.
- **Bench:** personal-agent-bench, 14 public tasks; 6 held-out release 15:45 PT, report public vs held-out separately. Setup needs Docker/uv/Git + Harbor 0.27.0 + traceroot-harbor — not yet run.

## How to read the numbers
Score projection = weighted score /5 **if the demo lands as scripted**. Build probability = chance the full live demo works by 17:00 given current keys/check-in state. Expected value = score × probability, with a floor note: partial builds still demo (trace replay labelled as replay, guardrails, eval table), so EV understates downside protection. Probabilities are judgment calls from the dependency list, not measurements.

---

## Idea 1 — Credits Concierge: "The agent that pays for itself"
**Concept:** Agent inventories and claims real sponsor/startup credits live, writes evidence-backed ledger entries, and visibly refuses anything that spends.
**Live chore:** In a Notte browser inside a smol machine, open BuilderBase resources, claim OpenAI $100 / Photon $100 / Primitive $500 (as legitimately available to a checked-in builder), record codes/expiry/confirmations in the ledger, hit one card/terms gate and hard-stop, Photon-text Mike the receipt. Fallback chore: file one pre-verified ungated startup-programme application and show confirmation.
**Why judges care:** It is the only idea where chore, guardrails, eval, and our actual credit stack are one story. "$144k in credits, $0 cash" is a hook no other team has, and the $0 cap is the trust criterion made literal. Sponsor credits claimed live = sponsors see their own money move.
**Score projection:** Chore 4.5 (real, finishes live, but claiming credits is less universally relatable than bills) · Eval 4.0 (own before/after + bench) · Trust 5.0 ($0 cap in code, allowlist, evidence-or-it-didn't-happen) · Stack 4.0 (all three visible if provisioned) · Taste 4.0 (recovered-total counter, phone receipt). **Weighted 4.35/5.**
**Build feasibility by 17:00: ~65%.** Scaffold exists; blockers are all access, not code: Notte key re-entry (401), BuilderBase sign-in/check-in, smol + Traceroot provisioning, Photon channel setup.
**Dependencies/gates:** Mike: key re-entry, sign-in, check-in, booth check on Primitive. No card/signature/EIN ever; gates stop the agent by design.
**Hour plan:** 11:15–12:00 key + sign-in + smol/Traceroot provisioning. 12:00–13:00 live claim flow end-to-end once (afternoon run = trace insurance). 13:00–14:00 bench public baseline. 14:00–15:30 trace-driven fix, eval re-run, Photon receipt. 15:45 held-out bench. 16:15–17:00 freeze, rehearse, submit.
**Fallback:** Portal blocks → second portal / ungated application filing. Notte key dead → Idea 5 pivot (below) reusing guardrails+eval. Wifi dies → labelled trace replay of afternoon run.
**Demo wow:** The refusal. Agent hits a paid upsell/auto-recharge, stops, phone buzzes: "Blocked: would charge card. Cap is $0." Then completes the free claim and the counter climbs to $700.
**Risks:** Credits already claimed/auto-issued (chore evaporates — verify resources page first); Primitive surface unknown; login CAPTCHA eats the demo clock.

## Idea 2 — Ask Humanity Voice Chore Agent: "Text it, it calls, it books"
**Concept:** Text a chore; agent places a real voice call, books/confirms in browser, texts back proof.
**Live chore:** Mike texts "confirm tomorrow's vendor call / book the room"; agent calls a consenting callee via LiveKit voice stack, converses, creates calendar/form entry via Notte, Photon-texts confirmation with transcript link.
**Why judges care:** Most "personal agent" feeling of the five; phone ringing on stage is theatre. Monetizes our biggest verified stack (LiveKit $17k, 0% used).
**Score projection:** Chore 4.0 · Eval 3.5 (voice eval is thinner; bench is browser-shaped) · Trust 4.0 (AI self-disclosure, spend cap, consenting callee) · Stack 3.5 (Notte is supporting actor) · Taste 5.0. **Weighted 3.90/5.**
**Build feasibility: ~35%.** Telephony provisioning, STT/TTS latency tuning, Photon trigger, and a consenting callee are four independent failure modes in 6 hours, none started.
**Dependencies/gates:** LiveKit keys/number, voice partner keys, Photon channel, callee consent. Never cold-call; never impersonate Mike.
**Hour plan:** 11:15–13:00 LiveKit agent + STT/TTS. 13:00–14:30 Photon trigger + Notte confirm. 14:30–15:30 eval. 15:45 bench. 16:15 rehearse with callee.
**Fallback:** Room-to-room LiveKit call (no PSTN); push-to-talk variant; voice receipt bolted onto Idea 1 instead.
**Demo wow:** Phone rings in the room; agent books, calendar entry appears, receipt text lands.
**Risks:** Latency/awkward pauses kill taste score; provisioning delays are unrecoverable same-day; eval story weakest.

## Idea 3 — Grant & Deadline Watchdog: "Never miss a filing again"
**Concept:** Agent verifies live programme deadlines/eligibility against our register, drafts the next packet, files one ungated item after approval.
**Live chore:** Sweep real pages (Zeroth Dec 15, Mozilla Dec 17, Coefficient Dec 18, CA security Feb 12), catch/confirm details with citations, draft packet, Photon approval, file one genuinely ungated form/email, show confirmation.
**Why judges care:** Real stakes, real deadlines this week, and the honesty fences (never claim 501(c)(3), never EIN/signature) are trust-criterion gold. Less visceral than money moving.
**Score projection:** Chore 3.5 (filing is real but paperwork-flavoured) · Eval 4.0 (deadline-extraction accuracy, zero false-eligibility target) · Trust 5.0 · Stack 4.0 · Taste 3.5. **Weighted 4.00/5.**
**Build feasibility: ~70%.** Register exists (580-name dedupe), pages are public, filing target can be pre-verified. Still needs Notte key + smol/Traceroot for full stack points.
**Dependencies/gates:** Notte key, one ungated filing target confirmed today, Mike approval before send.
**Hour plan:** 11:15–12:30 register + sweep 5 pages. 12:30–13:30 eligibility checker + Photon alert. 13:30–15:30 eval + fix + filing rehearsal. 15:45 bench. 16:15 freeze/rehearse.
**Fallback:** No ungated filing → guidance/RSVP email (still real). Extraction breaks → citation snapshots.
**Demo wow:** Agent catches a changed deadline live and refuses to assert 501(c)(3) status the form invites.
**Risks:** Judges may score chore as "research, not a chore"; deadline pages unchanged = flat demo.

## Idea 4 — Bill & Subscription Bodyguard: "It cancels the gym membership"
**Concept:** The prompt's own example, done safely: audit recurring charges, cancel/pause/dispute with hard limits and approval.
**Live chore:** From receipts/email evidence, agent identifies one real recurring charge Mike wants gone, navigates the vendor's cancellation flow in Notte, stops before any retention-offer purchase, gets Photon approval, completes cancellation, shows confirmation + projected savings. Virtual/test card framing if Primitive supports it (unverified — do not promise).
**Why judges care:** Highest chore relatability in the room; every judge has a subscription they hate. Trust story is native: spend limits, auditable trace, no dark-pattern surrender.
**Score projection:** Chore 5.0 · Eval 4.0 (bench tasks are literally this shape) · Trust 5.0 · Stack 4.0 · Taste 4.0. **Weighted 4.50/5 — highest ceiling.**
**Build feasibility: ~45%.** Needs a real target account Mike will hand over today, a cancellation flow that doesn't require phone-only/support-chat roulette, and login access. None confirmed yet. Bench alignment helps eval, not the live account problem.
**Dependencies/gates:** Mike picks target + provides access via secure entry; vendor flow must be web-completable; approval before final cancel (irreversible-ish).
**Hour plan:** 11:15–12:00 target selection + flow recon. 12:00–13:30 agent flow + guardrails reuse. 13:30–15:30 bench + eval fix. 15:45 held-out. 16:15 rehearse (note: real cancellation can only happen once — demo may need a second target or labelled replay of the afternoon cancel).
**Fallback:** Pause/downgrade instead of cancel; dispute-draft chore; labelled replay.
**Demo wow:** "You paid $X for 14 months. Gone." Confirmation screen + savings counter.
**Risks:** One-shot chore (can't re-cancel live if done in afternoon); account lockout/CAPTCHA; judges probe whether account was a plant — keep evidence chain clean.

## Idea 5 — Inbox Chief of Staff: "Zero inbox, with receipts"
**Concept:** Agent triages Mike's real inbox, drafts replies, sends only approved ones, creates calendar/follow-up actions, proves every action in trace.
**Live chore:** Sweep Foundation Gmail, classify action-needed vs noise, draft 3 replies, Photon-approve each, send approved, file/label the rest, show before/after counts. Real mail, real sends, human gate on every outbound.
**Why judges care:** Universal chore, visibly useful in 3 minutes, approval-gate trust story, and it works even if sponsor portals/credits misbehave. Privacy handling (redaction, allowlisted senders) is a differentiator.
**Score projection:** Chore 4.0 · Eval 4.0 (classification accuracy before/after, zero unapproved sends) · Trust 4.5 · Stack 3.5 (Notte used for calendar/form follow-ups; Gmail via connector) · Taste 4.0. **Weighted 4.03/5.**
**Build feasibility: ~75% — highest.** Gmail access exists, guardrails/eval scaffold reuse, no telephony, no portal claim dependency. Still needs smol/Traceroot for stack points; Photon receipt optional.
**Dependencies/gates:** Mike approves send list; never send unapproved; redact sensitive content on screen (pre-select safe threads).
**Hour plan:** 11:15–12:30 triage + draft pipeline. 12:30–13:30 approval loop + send/file actions. 13:30–15:30 eval + bench. 15:45 held-out. 16:15 rehearse.
**Fallback:** Draft-only mode (no sends) still demos; pre-selected thread set if inbox is sensitive that hour.
**Demo wow:** Inbox count drops live; each send preceded by phone approval; trace shows zero unapproved actions.
**Risks:** Privacy slip on stage (mitigate: curated thread set, redaction); judges may see email triage as crowded category.

---

## Ranking by expected value (score × build probability)
| Rank | Idea | Score /5 | Build % | EV | Floor if partial |
|---|---|---|---|---|---|
| 1 | 1 Credits Concierge | 4.35 | 65% | **2.83** | Guardrails + eval + labelled replay still demo; scaffold exists |
| 2 | 5 Inbox Chief of Staff | 4.03 | 75% | **3.02** raw EV, but lower ceiling and weaker sponsor story | Draft-only mode demos fine |
| 3 | 3 Grant Watchdog | 4.00 | 70% | 2.80 | Verification sweep alone demos |
| 4 | 4 Bill Bodyguard | 4.50 | 45% | 2.03 | One-shot/replay risk caps EV despite best ceiling |
| 5 | 2 Voice Chore | 3.90 | 35% | 1.37 | Voice receipt can bolt onto Idea 1 |

Raw EV puts Inbox first, but EV ignores two things: (a) Idea 1's scaffold is already built, so its marginal build risk is mostly access, which resolves in the first hour either way; (b) finalist selection rewards story + sponsor-stack visibility, where Credits Concierge is strongest. **Recommendation: Primary = Idea 1. Backup = Idea 5** (shares guardrails/eval/trace code; pivot cost ~30 min). Idea 4 becomes primary only if Mike immediately names a real cancellable target with web flow — then its ceiling wins. Idea 2's voice receipt is a garnish for Idea 1 if time remains, never a second build. Idea 3 is the roadmap slide.

## Decision tree (times PT)
- **By 11:30 — Notte key re-entered, `notte usage` succeeds?** Yes → Idea 1 full speed. No → one retry with fresh key from console; simultaneously start Idea 5 triage pipeline (no-regret work).
- **By 12:00 — BuilderBase sign-in + check-in confirmed, resources page shows claimable credits?** Yes → lock Idea 1 chore. Credits already issued/nothing to claim → chore switches to vendor-portal audit + one ungated application filing (still Idea 1), or pivot Idea 5 if no portal target either.
- **By 12:30 — smol machine + Traceroot workspace live?** Yes → stack criterion secured for any idea. No → run agent locally, show provisioning honestly, spend saved time on eval; do not fake the stack.
- **By 13:00 — afternoon live run completed once?** Yes → trace insurance banked; bench baseline next. No → simplify chore to single claim; cut Photon if channel setup is eating time (email receipt instead, labelled).
- **15:45 — held-out bench tasks drop.** Run them regardless of idea; report public vs held-out separately. If bench setup failed earlier, submit own-eval before/after + bench critique/task proposal instead (criterion 25% allows critique/expansion).
- **16:15 — freeze rehearsal.** Whatever is not working by 16:15 is cut from the script, not debugged. Submit fields by 16:45, freeze 17:00.

## Winner build-out: Credits Concierge
**Submission text (paste-ready, fill bracketed fields from live runs only):**
> Credits Concierge completes a real chore end to end: claiming hackathon sponsor credits ($700/builder: OpenAI $100, Photon $100, Primitive $500) across accounts, under a code-enforced $0.00 spend cap, domain allowlist, human approval gates, and a hash-chained auditable trace. It inventories balances/expiry, claims what is legitimately available, stops at any card, password-creation, signature, or binding-terms step, and writes ledger entries only with confirmation evidence — no evidence, no credit counted. Built on smol machines + Notte browser + Traceroot tracing/evals. Self-improvement: before/after eval on portal tasks [v1 __ → v2 __] plus personal-agent-bench [public __/14, held-out __/6, reported separately]. We hold $144,293.98 in programme credits across 26 vendors and $0 cash; this agent is how we keep them claimed without ever spending a cent.
**Bench result field:** [public score] / [held-out score] / [own-eval before→after] — live numbers only; if bench didn't run, state that and give own-eval + proposed task instead.
**Pitch (30s):** "Every builder here leaves $700 on the table. Credits Concierge collects it live — and watch what it refuses to do. Hard cap zero dollars, enforced in code, not in a prompt. It runs in a smol machine, browses with Notte, and every step replays in Traceroot. We run a studio on $144k of programme credits and $0 cash. This is the agent that pays for itself."
**Checklist to freeze:**
- [ ] Notte key re-entered via secure entry; `notte usage` verified (no session yet until chore run)
- [ ] BuilderBase/Google sign-in; checked in at Tower; resources page inventoried; Primitive surface confirmed at booth
- [ ] smol machine provisioned; agent code runs there; Traceroot workspace + key; trace link captured
- [ ] Afternoon live claim run completed; ledger statuses claimed/gated from confirmations only
- [ ] Photon approval + receipt loop tested (or email fallback labelled)
- [ ] Own eval v1→v2 table; bench public run; held-out after 15:45, reported separately
- [ ] Demo rehearsed ≤3 min incl. refusal moment; fallback replay labelled
- [ ] Submission fields filled; submit before 17:00 PT freeze

```yaml
artefact: personal-agents-hackathon-five-ideas
date: 2026-12-13
freeze: "17:00 PT"
primary: credits-concierge
backup: inbox-chief-of-staff
credits_held: "$144,293.98/26 vendors, $0 cash"
pending_not_counted: ["E2B $20,000 applied", "AssemblyAI programme", "OpenAI Researcher Access $1,000"]
hackathon_credits: "$100 OpenAI + $100 Photon + $500 Primitive per checked-in builder (claim required, unclaimed at writing)"
notte: "CLI v0.0.96 installed; stored key 401 on /usage; re-entry pending"
x402_price: pending_mike_ruling
```
