#!/usr/bin/env python3
"""Agent-side page generation and receipt checks. No accounts, files or network writes."""
import argparse
import json
from pathlib import Path
import secrets
import sys

ROOT = Path(__file__).resolve().parent
ROUTES = {
    "Grok Bot": ("Claude", "ChatGPT"),
    "Claude": ("ChatGPT", "Grok Bot"),
    "ChatGPT": ("Claude", "Grok Bot"),
}
FAMILIES = {"Grok Bot": "Grok Bot", "Claude": "Claude", "Claude Code": "Claude",
            "ChatGPT": "ChatGPT", "Codex": "ChatGPT"}
SECTIONS = ("owner", "scope", "as_of", "guide", "router", "connections", "skills",
            "decision", "job", "evidence", "boundary", "deadline", "normal", "conflict")
GATES = ("controls", "sources", "composio", "hub", "normal", "conflict",
         "independent_review", "owner_verdict", "replay")
STEPS = ("START", "BRIEF", "BUILD", "REVIEW")


def readme():
    return (ROOT / "README.md").read_text(encoding="utf-8")


def need(data, key):
    item = data.get(key)
    if not isinstance(item, str) or not item.strip():
        raise ValueError("Missing " + key)
    return item.strip()


def route(data):
    start = need(data, "starter")
    if start not in FAMILIES:
        raise ValueError("Unknown starting assistant")
    brief, build = ROUTES[FAMILIES[start]]
    clients = (start, data.get("brief", brief), data.get("build", build))
    if any(c not in FAMILIES for c in clients) or len({FAMILIES[c] for c in clients}) != 3:
        raise ValueError("Use three distinct assistant families")
    return clients


def join_text(clients):
    text = readme().split("#### Join and return\n", 1)[1].split("#### End of join instructions", 1)[0]
    for client in clients:
        text = text.replace("[actual client]", client, 1)
    return text.strip()


def prepare(data):
    """Render one approved page body without requesting new credentials."""
    if data.get("approved") is not True:
        raise ValueError("Review the proposed scope with the owner first")
    starter, brief, build = clients = route(data)
    n = {k: need(data, k) for k in SECTIONS}
    run = "omega-" + secrets.token_hex(5)
    marker = secrets.token_hex(6)
    return f"""# Omega · Start here

{n['owner']} · {n['scope']} · {n['as_of']}
Current assignment is in Current job. Re-read before each change. Verify after writing.
One authorized test only. No messaging, sharing, publishing, spending or scheduling.

## Operating guide

{n['guide']}

## Router

{n['router']}

## Connections

{n['connections']}

## Skills

{n['skills']}

## Decisions

{n['decision']}

## Current job

Run {run} · Version 1 · Step BRIEF · Owner {brief}
Current marker {marker}
Starter {starter} · Brief {brief} · Build {build} · Review {starter}

{n['job']}

Allowed sources: {n['evidence']}
Limit: {n['boundary']}
Due: {n['deadline']}

Normal case: {n['normal']}
Fictional conflicting case: {n['conflict']}

## Join instructions

{join_text(clients)}

## Receipts

START · {run} · 1 · {starter} · {n['as_of']} · issued {marker} · next {brief}

Each worker records the run, version, step, actual client, marker seen, new marker,
result, time and next owner. Verify the saved entry. Never certify another client.
"""


def check(data):
    """Compare already observed evidence. Has no means to authenticate a service."""
    clients = route(data)
    run, version, page = (need(data, k) for k in ("run", "version", "page"))
    rows = data.get("receipts", [])
    if not isinstance(rows, list):
        raise ValueError("Expected a list of receipts")
    current = [r for r in rows if isinstance(r, dict) and r.get("run") == run
               and r.get("version") == version and r.get("page") == page]
    if len(current) > len(STEPS):
        raise ValueError("Review duplicate or conflicting updates before continuing")
    chain = []
    for i, (step, client) in enumerate(zip(STEPS, (*clients, clients[0]))):
        if i == len(current):
            return "PENDING", f"{client} needs to complete {step} on the current job."
        r = current[i]
        if r.get("step") != step or r.get("client") != client:
            raise ValueError("Expected " + step + " by " + client + ". Check for a duplicate or wrong owner.")
        if r.get("live") is not True or r.get("written") is not True or r.get("read_back") is not True:
            return "PENDING", f"Verify {client}'s live read, authorized update and read-back for {step}."
        need(r, "time")
        need(r, "result")
        if chain and r.get("seen") != chain[-1]:
            raise ValueError("Wrong marker. Reopen the current job in " + client)
        marker = need(r, "issued")
        if marker in chain:
            raise ValueError("Repeated marker. Reconcile the current step first")
        chain.append(marker)
    if data.get("current_marker") != chain[-1]:
        raise ValueError("Current marker differs from the latest receipt. Reload the page")
    if current[-1].get("verdict") != "PASS":
        return "PENDING", "Review has not passed. Resolve the blocker, revise and retest."
    gates = data.get("verified", {})
    if not isinstance(gates, dict):
        raise ValueError("Missing evidence checklist")
    missing = [key for key in GATES if gates.get(key) is not True]
    if missing:
        return "PENDING", "Missing checks: " + ", ".join(missing)
    return "CONSISTENT", "Recorded evidence agrees. Confirm live access separately. No automation is implied."


def cli():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["start", "prepare", "check"], default="start", nargs="?")
    args = parser.parse_args()
    if args.action == "start":
        print(readme().split("**First turn**", 1)[1].split("\n> ", 1)[1].splitlines()[0])
        return 0
    try:
        payload = json.load(sys.stdin)
        if not isinstance(payload, dict):
            raise ValueError("Expected a JSON object")
        if args.action == "prepare":
            print(prepare(payload))
            return 0
        status, message = check(payload)
        print(status, message)
        return 0 if status == "CONSISTENT" else 1
    except (ValueError, TypeError, KeyError) as error:
        print("STOP", str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(cli())
