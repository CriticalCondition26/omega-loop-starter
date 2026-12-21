"""Synthetic, offline tests. No provider login and no business data."""
import itertools
from pathlib import Path
import sys
import unittest

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import omega


def run_fixture(clients):
    seat = dict(zip(("starter", "brief", "build"), clients))
    common = dict(run="practice-1", page="test-home", version="1")
    rows = []
    for index, (step, client) in enumerate(zip(omega.STEPS, (*clients, clients[0]))):
        rows.append(dict(**common, step=step, client=client, live=True,
                         written=True, read_back=True, time=f"10:0{index}",
                         result="Fictional example", seen=str(index),
                         issued=str(index+1)))
    rows[-1]["verdict"] = "PASS"
    return dict(**common, **seat, current_marker="4", receipts=rows,
                verified={k: True for k in omega.GATES})


class TestOnboarding(unittest.TestCase):
    def setUp(self):
        self.job = run_fixture(("Claude", "ChatGPT", "Grok Bot"))

    def test_all_starting_routes_and_client_variants(self):
        for origin in omega.FAMILIES:
            clients = omega.route(dict(starter=origin))
            self.assertEqual(len(set(map(omega.FAMILIES.get, clients))), 3)
            notes = {k: "Fictional " + k for k in omega.SECTIONS}
            page = omega.prepare(dict(**notes, approved=True, starter=origin))
            for name in clients:
                self.assertIn(name, page)
            self.assertIn("Join my Omega Loop at", page)
            self.assertNotIn("[actual client]", page)
            self.assertNotIn("github.com", page)
            for k in notes.values():
                self.assertIn(k, page)
            self.assertNotEqual(page, omega.prepare(dict(**notes, approved=True, starter=origin)))
        for clients in itertools.permutations(omega.FAMILIES, 3):
            if len({omega.FAMILIES[c] for c in clients}) < 3:
                with self.assertRaises(ValueError):
                    omega.route(run_fixture(clients))
            else:
                self.assertEqual(omega.check(run_fixture(clients))[0], "CONSISTENT")

    def test_no_permission(self):
        with self.assertRaises(ValueError):
            omega.prepare({"starter": "Grok Bot"})

    def test_pending_at_every_step(self):
        for i, step in enumerate(omega.STEPS):
            job = dict(self.job, receipts=self.job["receipts"][:i])
            result, next_action = omega.check(job)
            self.assertEqual(result, "PENDING")
            self.assertIn(step, next_action)

    def test_other_run_cannot_close_this_job(self):
        for prop in ("run", "page", "version"):
            job = run_fixture(("Grok Bot", "Claude", "Codex"))
            job["receipts"] = job["receipts"][:3]
            job["receipts"][-1][prop] = "stale"
            self.assertIn("BUILD", omega.check(job)[1])

    def test_copied_marker_wrong_owner_and_duplicate(self):
        for k, v in (("seen", "bad"), ("issued", "1"), ("client", "Grok Bot")):
            job = run_fixture(("Claude", "ChatGPT", "Grok Bot"))
            job["receipts"][1][k] = v
            with self.assertRaises(ValueError):
                omega.check(job)
        self.job["receipts"].append(self.job["receipts"][1])
        with self.assertRaises(ValueError):
            omega.check(self.job)

    def test_missing_checks_and_rejected_draft(self):
        for field in omega.GATES:
            partial = self.job["verified"].copy()
            del partial[field]
            self.assertEqual(omega.check(dict(self.job, verified=partial))[0], "PENDING")
        for k in ("live", "written", "read_back"):
            job = run_fixture(("ChatGPT", "Claude", "Grok Bot"))
            job["receipts"][1][k] = False
            self.assertEqual(omega.check(job)[0], "PENDING")
        self.job["receipts"][-1]["verdict"] = "RETURN"
        self.assertEqual(omega.check(self.job)[0], "PENDING")

    def test_changed_page(self):
        with self.assertRaises(ValueError):
            omega.check(dict(self.job, current_marker="old"))

    def test_entry_points(self):
        for name in ["AGENTS.md", "CLAUDE.md", "GROK.md", "START-HERE.md",
                     "skills/omega-setup/SKILL.md"]:
            self.assertIn("README.md", (omega.ROOT/name).read_text(encoding="utf-8"))
        self.assertNotIn(".html", omega.readme())


if __name__ == "__main__":
    unittest.main()
