---
name: omega-handoff
description: Coordinate a versioned job between assistants using an operator-owned Notion page, an independent check and an approved correction that survives the next run.
---

# Hand one job to another assistant

For a first installation, run [README.md](../../README.md) in chat. The instructions below apply to a job after setup. Use live writes when authorized. A manual example is only a rehearsal.

One person owns the outcome. Choose one coordinator, one active worker per step and a reviewer who did not produce the work. Start in a private test space. Never assume a named tool is callable. Read the approved operating guide and router. Make no external changes without specific authorization.

## Step 1. Prove the shared page

Use docs/connections.md. Start a fresh session for each actual surface. Have the operator place a new phrase on the current page without disclosing it in chat. Give each assistant only the page link and the job. Compare the returned phrase, version, decision, scope and next owner. Stop for a missing or stale field. Test a writer with a separately authorized append and read-back. Human posting is valid, but record that distinction.

## Step 2. Run the job with one record

A useful test is a one-page briefing or a one-chart explainer. These are example roles. Replace them if different tools do better on the user's task.

1. **Coordinator · Grok Bot.** Read the index and current job. Confirm the version, permission, finish line and owner. Identify the next capable worker. If no tested dispatch connection exists, give the operator one short instruction to paste in that tool. Do not mark the job started yet.
2. **Brief · Claude or Claude Code.** Read the active version and approved evidence. Reply with the job ID, version and acceptance before drafting. Prepare the brief, script and shot list if relevant. Separate supported claims from missing evidence. Return an artifact reference and a clear build request.
3. **Build · ChatGPT or Codex.** Start fresh. Retrieve the same record, approved brief and source. Confirm version and owner. Build the draft within the permissions of that tool, or provide a specification and mark the build blocked if runtime access is missing. Record the result and version.
4. **Independent check · Grok Bot reviewer, another assistant or human.** Open the output itself. Check dates, calculations, source of each claim, format, privacy and authority. Use a basic check for missing fields and an independent reasoning pass for disputed claims. Return PASS, RETURN or BLOCKED with the version, reason and evidence. The author cannot accept their own output.
5. **Correction.** Send a failed item to its owner. Change the output version. Have the reviewer check the revised artifact against the same evidence. After two failed corrections or an access conflict, stop with the decision the operator needs to make.
6. **Owner.** Show what changed, what requires judgment, and a link to the checked version. A review pass does not authorize publication. The owner decides whether to accept it, and separately whether a repeated correction should become a standing rule.
7. **Next run.** Record one approved change in the right skill or project branch with the example, owner, date and a failure case. Replay it on a different input in a fresh chat. Capture the outcome. If the rule fails or conflicts with another project, revise it with the owner.

Before each update re-read the current row. If it changed, stop and reconcile. Keep one current version. The owner or an authorized writer posts the update, then reads it back. No copied chats. No second independent task list.

## Paste these prompts one at a time

**Coordinator**

> Read the linked job in our shared hub. State version, decision, source, next owner and stop conditions. Give me the exact next request. Mark the step waiting until the worker confirms receipt. Do not message anyone.

**Worker**

> Read the current record. Confirm the job, version and acceptance. Complete only your assigned step. Return the draft or output reference, evidence, unknowns and one next action. If an input or tool is missing, stop. Never claim another assistant ran.

**Reviewer**

> Check the output independently against the approved scope and sources. Recalculate the important number. Report PASS, RETURN or BLOCKED with the tested version, evidence and exact fix. Hold for the owner.

**Learning**

> What did I have to repeat? Suggest one narrow rule. Show where it belongs and one situation where it would be wrong. Wait for approval, then test it on another case.

## What counts as connected?

- **Manual** means someone pasted a snapshot. Mark its date, gaps and expiry. It cannot pass the live test.
- **Shared context** means distinct tools recovered the current decision directly. A person can still relay the work.
- **Direct dispatch** requires a separately authorized runtime or integration. Give one fictional job a unique ID. Observe request, acceptance, completed result, independent review and a returned receipt. Confirm that replaying the same ID does not start a second job. A bot naming another assistant is insufficient.
- **Scheduled** requires an authorized scheduler, observed run log and a failure signal. Never infer it from shared context.

## An optional first scheduled check

Propose one weekday run at the operator's time and timezone. Pick one safe source, threshold, data freshness limit, reporting destination, owner, pause method and expiry. Use a private test inbox or the operator's own review screen. Obtain explicit approval before enabling any schedule. Test an ordinary day, one breach, a repeated alert, a late source and a disconnected source. Require a receipt even on a quiet day. A missing report is UNKNOWN. Never auto-fix spend, audiences or messages.

## Did the loop help?

Run the same job once by hand and again with the loop. Record setup minutes separately. Compare operator minutes, total team effort, elapsed time, repeated explanations, rework, missed risks and accepted outputs. Log the account or meeting that benefited from any saved time. If quality drops or oversight takes longer than the task, simplify it before adding another agent.
