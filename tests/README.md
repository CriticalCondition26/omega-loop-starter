# Check the starter

Run `python3 -B tests/test_omega.py` to test the conversational routes and receipt checks. The tests cover every starting client, missing evidence, duplicate updates, stale versions, wrong accounts and incomplete approvals. The cases use simulated data. In a fresh assistant, give it README.md and ask “Run this repo.” Expect one relevant question. A resume should read the authorized job and recover the next step. A user declining access should receive a draft with a clear gap.

For a live pilot, use a private test workspace you own. Start from one of the three families. Confirm the first working result, have the other two assistants act on the same page in order, and verify the returned output and rule. Repeat from another starting tool with a new run. Never grant access to real business records for a demo.

## Legacy offline guide

Run `python3 tests/check.py` from the repository root with Python 3.10+ and Node.js 20+. No package manager, network or account is required. The checks use a small simulated DOM to exercise page logic, then independently open the generated archive. They do not demonstrate external service access.

## Browser check before a rollout

1. Download the HTML and open it offline. Check all six steps at desktop width and 390 px. Confirm inputs and buttons are reachable, including the dialog on a small screen.
2. Enter a harmless phrase on step one. Switch to Jane and back. Verify your answer is unchanged. Save and resume your own progress.
3. Select a 2 with blank evidence. Expect a 1. Enter evidence and verify a 2. Mark a service blocked. The foundation stays pending.
4. In step five use dummy values. Confirm the test prompt does not include the phrase. Use one wrong phrase. Expect a mismatch. Replace it, then change the version and check the results clear.
5. Download the private kit, open it and inspect each file. Keep it outside the repo. Verify all gaps remain visible. Run the practice exercise before connecting any production accounts.
