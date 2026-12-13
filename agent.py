"""Credits Concierge agent. Keys from env only (secure entry / vault), never code/chat.
Run inside smol machine; browser via Notte CLI; spans to Traceroot if key present."""
import os, subprocess, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from guardrails import check_url, check_spend, gate, TraceLog, GuardrailViolation

NOTTE = os.path.expanduser("~/workspace/bin/notte")
RESOURCES = "https://builderbase.com/track-dashboard/personal-agents-hackathon/resources"
EXPECTED = [  # per checked-in builder, public listing Dec 13
    {"sponsor":"OpenAI","amount":100},{"sponsor":"Photon","amount":100},
    {"sponsor":"Primitive","amount":500}]

def notte(*args):
    env = {**os.environ, "NOTTE_API_URL":"https://api.notte.cc","NOTTE_REQUEST_ORIGIN":"cli"}
    assert env.get("NOTTE_API_KEY"), "NOTTE_API_KEY missing: secure entry required"
    return subprocess.run([NOTTE,*args], env=env, capture_output=True, text=True, timeout=120)

def main():
    trace = TraceLog()
    check_spend(0.00); check_url(RESOURCES)
    trace.log("run_start", chore="claim_hackathon_credits", spend_cap=0.00)
    usage = notte("usage"); trace.log("notte_usage", ok=usage.returncode==0)
    # Live steps (Mike sign-in/check-in first): open resources, inventory, claim each,
    # gate() before any card/password/signature/purchase; record code+expiry in ledger.
    ledger = [{"sponsor":e["sponsor"],"amount":e["amount"],"status":"pending_live_run"}
              for e in EXPECTED]
    trace.log("ledger", entries=ledger)
    print(json.dumps({"ledger":ledger,"total_expected":700,
          "note":"statuses become claimed/gated only from live confirmations"}, indent=2))

if __name__ == "__main__":
    try: main()
    except GuardrailViolation as e: print(f"STOPPED BY GUARDRAIL: {e}"); sys.exit(2)
