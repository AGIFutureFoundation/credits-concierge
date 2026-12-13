"""Hard guardrails: enforced in code, not prompts."""
import hashlib, json, time
from urllib.parse import urlparse

SPEND_CAP_USD = 0.00                      # hard cap; any charge attempt aborts
ALLOWLIST = {"builderbase.com","notte.cc","api.notte.cc","app.traceroot.ai",
             "platform.openai.com","photon.codes","primitive.dev"}
APPROVAL_GATES = {"card_entry","password_creation","signature","purchase",
                  "account_creation","terms_acceptance_binding"}

class GuardrailViolation(Exception): pass

def check_url(url):
    host = urlparse(url).hostname or ""
    if not any(host==d or host.endswith("."+d) for d in ALLOWLIST):
        raise GuardrailViolation(f"domain not allowlisted: {host}")

def check_spend(amount_usd):
    if amount_usd > SPEND_CAP_USD:
        raise GuardrailViolation(f"spend ${amount_usd} exceeds cap ${SPEND_CAP_USD}")

def gate(action, approved=False):
    if action in APPROVAL_GATES and not approved:
        raise GuardrailViolation(f"human approval required: {action}")

class TraceLog:
    """Hash-chained append-only audit log; replayable, tamper-evident."""
    def __init__(self, path="trace.jsonl"):
        self.path, self.prev = path, "GENESIS"
    def log(self, event, **kw):
        rec = {"ts": time.time(), "event": event, "prev": self.prev, **kw}
        rec["hash"] = hashlib.sha256(json.dumps(rec, sort_keys=True).encode()).hexdigest()
        self.prev = rec["hash"]
        with open(self.path, "a") as f: f.write(json.dumps(rec)+"\n")
        return rec
