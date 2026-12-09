#!/usr/bin/env python3
"""72-Hour Zero-Capital $500 Playbook — entry program.

Writes one short, step-by-step playbook to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). The playbook is fixed text: it is fully
deterministic, uses only the standard library, makes no network calls and
needs no keys. Every step names the exact platform, the exact buyer and
their pain point, the exact deliverable, the exact price, and the exact
outreach message, so a solo developer with $0 upfront and an AI coding
assistant can start today and be paid $500 within 72 hours.
"""

import os

PLAYBOOK = """72-HOUR $0-TO-$500 PLAYBOOK
HOUR 0-4 — BUILD PROOF. Buyer: Shopify owners doing $5k+/mo whose product page loads over 3s. With your AI assistant, rebuild one demo product page (compressed images, sticky buy button, trust badges), host it free on Netlify, and screenshot before/after.
HOUR 4-8 — FIND 50 BUYERS. On X, search "Shopify store"; list 50 owners with a live store and a slow page.
HOUR 8-24 — SEND THIS DM 50 TIMES: "Hi [Name], your [product] page took 4.1s to load on my phone — about 20% of shoppers leave. I rebuilt your page loading in 1.2s: [link]. I will do yours for $250 in 24h — you pay only when it is live. Want it?"
HOUR 24-48 — DELIVER. The first 2 yeses are the $500. Rebuild each page with the AI assistant, deploy it, and send a Stripe payment link on delivery.
HOUR 48-72 — CLOSE. Collect $250 per page on completion. Ask each buyer for a 2-line testimonial, post it, DM the next 50.
MATH: 2 x $250 = $500. Cost $0 (Netlify free, X free, AI assistant free tier)."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = PLAYBOOK.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"playbook is {len(text)} chars, must be 1-1000")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
