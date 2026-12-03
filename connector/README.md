# Ryze AI connector

This plugin adds the Ryze AI remote MCP server, `https://connector.get-ryze.ai/mcp`, to Claude Code under the name `ryze`. It contains no skill and no code: only the server address.

Claude can pull backlinks, referring domains, anchors, and new and lost links from DataForSEO through Ryze. It can also read Search Console clicks and GA4 referrals after you connect those accounts in Ryze. Ryze supports 50+ integrations and can connect up to 20 workspaces. Available tools depend on the workspaces you select and the platforms you connect.

## Install

Add this repository's marketplace, then enter this command at the Claude Code prompt:

```
/plugin install ryze-connector@claude-backlink-skills
```

Claude.ai and Claude Desktop use a custom connector instead (Customize > Connectors > Add custom connector, same URL); the steps are in the [Ryze guide for Claude](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-claude-backlink-skills&utm_content=connector_readme_claude). For your own agent or scripts, create an API key in Ryze (Workspace Settings > Profile > API keys) and send it as `Authorization: Bearer rk_live_...`.

Start a new chat after connecting. If you add another platform in Ryze later, remove and re-add the connector, then start a new chat to load the new tools.

## Permissions

Ryze splits its tools into read-only tools, which change nothing in your accounts, and write or delete tools, which can change live campaigns. The backlink skills only read: they never upload a disavow file, add a redirect or send an email. Keep tool approval on in your agent; in Claude, set the write and delete tools to Needs approval so Claude asks first ([Ryze permissions guide](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-claude-backlink-skills&utm_content=connector_readme_permissions)). Disconnecting removes access to every workspace at once.

To remove the plugin: `/plugin uninstall ryze-connector@claude-backlink-skills`.
