---
title: Install the skills
---

# Install the skills

Pick the app you use. Menus and commands change often, so each section links to the app's own instructions. These steps were last checked on 26 December 2026.

Before you start:

- **Read the skill.** It is a plain text file, and each skill's page links to it. A skill tells an assistant what to do, so treat one from anywhere, including here, as you would any other download.
- **Check what you may share.** Whatever you ask the assistant to look at goes to the company that runs it. Don't give it confidential, personal or customer information unless your organisation allows it.

## Claude Code

Type these two commands in Claude Code:

```text
/plugin marketplace add markbac/markbac.github.io
/plugin install vitruvian@markbac
```

This downloads the whole website repository, about 40 MB, and installs every skill. Claude uses a skill when your request matches it. You can also start one yourself by typing its name, for example `/vitruvian:ai-change-review`.

**Update.** Claude Code does not update these skills by itself. In a terminal, run:

```text
claude plugin marketplace update markbac
claude plugin update vitruvian@markbac
```

Then restart Claude Code. For automatic updates, type `/plugin`, open **Marketplaces**, choose **markbac** and turn on auto-update.

**Remove.** In a terminal, run:

```text
claude plugin uninstall vitruvian@markbac
claude plugin marketplace remove markbac
```

See also [Claude Code's own instructions](https://code.claude.com/docs/en/discover-plugins).

## The Claude app

1. Download the ZIP file from the skill's page. Don't unzip it.
2. In Claude's settings, open **Capabilities** and check that **Code execution and file creation** is on. In a Team or Enterprise plan, an owner may have to allow it.
3. Open **Plugins** in the sidebar, click **Add**, choose **Upload plugin** and pick the ZIP file. If your sidebar shows `Customize` instead, open `Customize`, then **Skills**, and upload the skill there.
4. Turn the skill on in your list.

To update a skill, download it again and replace the old one. See also [Anthropic's own instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## Other tools

The skills follow the open [Agent Skills](https://agentskills.io/) format, which other coding assistants can read too. Many of them look in a folder called `.agents/skills/`, either in your project or in your home folder.

1. Check your tool's own documentation for the folder it uses.
2. Download the ZIP file and unzip it there, so that you have `.agents/skills/ai-change-review/SKILL.md`.
3. Restart the tool.

These skills have been tested only with Claude.
