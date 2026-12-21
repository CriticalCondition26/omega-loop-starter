# Connect one account at a time

A good first job is “Show me what needs a decision before my first meeting.” Choose systems from your own week. The assistant runs setup in the current chat using its authorized tools. Sign in on each provider’s own screen. For onboarding follow the [main interview](../README.md).

## 1. Pick the smallest useful set

Create a private Notion test page with a neutral name. Put a new, harmless test phrase, a version, an owner and one decision there. Choose a non-sensitive item you recognize in work mail, an event in your calendar and a current document or task in your most-used work app. Select examples you have permission to read. Do not grant broad access just for this exercise. If app permissions are too broad, use a test workspace or stop.

## 2. Set up Composio for the pilot

Open the [Composio setup selector](https://composio.dev/mcp) and choose the exact assistant you are testing. Follow the installer for that client if your policies permit it. For a compatible remote MCP client, the [hosted connection guide](https://docs.composio.dev/docs/composio-connect) describes the address `https://connect.composio.dev/mcp`. Sign in on the provider's own screen. Check the account label, permission scope and workspace. Never send any sign-in link or key to the chat. If a route already works, test it before adding another.

Ask the assistant:

> Use Composio to discover available read actions for my approved apps. List the service names, account labels, available read actions and missing access. Hide secrets and account IDs. Do not request new permissions, read contents or change anything. Stop if account choice is ambiguous.

After choosing an account, ask it to retrieve one harmless known item on that route. Approve the specific read first. Check its answer directly at the source. Record a current Composio read on the primary assistant. Repeat discovery and one live Composio read on each assistant where Composio is part of the setup. A native app can cover a separate service, but cannot prove the Composio test passed.

## 3. Choose a route into the same Notion page

If the Notion read already works through Composio, you can use that. Otherwise, use an authorized native option. Menu names and availability vary by plan, workspace and device. Confirm the exact client used. A connected web chat does not prove a coding tool has access.

| Surface | How to start |
| --- | --- |
| Claude | In Connectors, look for Notion and authorize the intended workspace. Check the [Notion connection guide](https://developers.notion.com/guides/mcp/get-started-with-mcp). |
| Claude Code | Check existing servers with /mcp. If appropriate, follow the Notion guide to add the remote Notion server, then authenticate in /mcp. |
| ChatGPT | Use [Settings → Plugins → Notion → Connect](https://help.openai.com/en/articles/12532955-notion-app-and-setup-in-chatgpt) where available. Verify the workspace with a live read. Test writes separately only if available and authorized. |
| Codex | Use the Notion connector available to this environment, or the Codex configuration in the [Notion MCP guide](https://developers.notion.com/guides/mcp/get-started-with-mcp). Confirm with a new session in that same environment. |
| Grok Bot | Open [Connect apps](https://docs.grok.com/grok-bot/computer-and-apps), select Notion if offered, authorize and check the installed app. Test from the intended bot. [Grok chat connectors](https://docs.grok.com/grok/connectors) are a separate check. |

For an authorized local setup only, the documented Claude Code command is:

```sh
claude mcp add --transport http notion https://mcp.notion.com/mcp
```

For Codex CLI, if no such entry exists, add only this block to the local user configuration at ~/.codex/config.toml. Preserve all other settings. Then run `codex mcp login notion` and authenticate in the browser.

```toml
[mcp_servers.notion]
url = "https://mcp.notion.com/mcp"
```

Use a permitted alternative or a manual handoff if a client or policy blocks a tool. Do not bypass a restriction. Never store credentials or private server configurations in this repository.

## 4. Prove what works

Choose the actual app in a fresh session. Give it only the private page link and the following request.

> Read this one page from the source in the approved workspace. Return the page title, marker, version, decision, next owner, allowed action and last edit time if available. Do not use prior chat or guess. If blocked, name exactly what failed. Make no changes.

Check the answer against the page. In each additional app, ask for a safe detail you can verify without giving it away. Example checks include the date of a known sent item, start time and timezone of a calendar event, or version and owner of a brief. State the account you chose. Never put raw records in the log.

For a tool that must write, obtain specific permission for one harmless append to a private test page. Append one unique receipt once, retrieve it independently and confirm from a second tool. If the result is unclear, inspect the page before retrying. If only a human edits the handoff, mark it human-posted and leave assistant writes unverified.

| Route | Assistant | App and account label | Intended permission | Observed result and date | Gap / retest |
| --- | --- | --- | --- | --- | --- |
| Example only | Claude | Work calendar · test | Read | Correct time and zone on known meeting | No write required |

If the answer is wrong, verify the account, scope, page sharing, action list and source timestamp. Retry once after fixing a specific issue. Mark an untested account as pending. Use the old process until a fresh test passes.
