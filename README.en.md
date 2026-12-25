# Decision Interview

[한국어](README.md) · [Changelog](CHANGELOG.md) · [Evaluation](evals/README.md)

A planning conversation can revisit settled choices while leaving consequential decisions unresolved.
A request to “ask me questions” does not specify what to ask first or when to stop.
Decision Interview is a standalone skill that prioritizes unresolved decisions and their prerequisites.
It preserves agreed conditions and closes with decisions, open questions, and a useful next step.

## How it works

- Check the conversation and supplied evidence before asking; separate discoverable facts from human choices.
- Keep pending topics and relevant dependencies in a short, visible conversation recap, normally asking one question at a time.
- When the improvement goal is open, first ask what should change. Use the supplied material as context. If the user already gave the goal, move directly to the next decision.
- If the user rejects a question's focus, do not reoffer the remaining options. Restate the goal, and ask an open question first if the new goal is still unclear. If they also name what to compare next, go straight to it. If they only drop one option, keep comparing the rest.
- Compare options in the same situation, showing the action, its consequence, and the cost of choosing it. Accept combinations.
- By default, leave the question and every option in the closing chat message. Use a host choice UI only when it is known to stay visible and answerable until the user replies, accept free text, and never submit a default on timeout. If the turn ends before the reply, the choice must remain visible and answerable after the turn ends. If the user loses the options, restore them in their original order.
- Separate decisions, verified facts, proposals, and uncertainty; preserve exact quantities, exclusions, exceptions, and ordering.
- Revisit only affected choices after a revision. Resolve conflicting requirements and unclear delegation at the necessary boundary.
- Turn repeated deferrals into evidence gathering or a next step. Exclude credentials and minimize personal information in recaps and handoffs.

There is no fixed question count, ambiguity score, required subagent, MCP server, or automatic file storage.
The skill instructions are in English; the conversation follows the user's language.

### Reply wait settings

With the default `wait`, the interview asks the original question and waits for your answer without asking how long you need. You can override it in the interview:

- “For this interview, wait two minutes per question. If I haven't replied, defer it and move to the next independent topic.”
- “For this question only, use option 1 as a planning assumption if I haven't replied in five minutes.”
- “From now on, wait until I answer.”

The clock starts when the question is visible. If time runs out and you specified a fallback, the interview uses it to continue, including asking questions that depended on that choice. The handoff identifies the fallback you delegated. Without a fallback, the interview defers the question and moves to an independent topic, or summarizes what's blocked if none remains. If the host cannot keep the question answerable and resume on timeout, or the timed-reply instructions cannot be read, the skill explains the limit and waits for your reply. The procedure lives in [references/timed-replies.md](skills/decision-interview/references/timed-replies.md), which the skill reads only for timed replies.

To use another default in every interview, put a line like the one below, with a positive duration, in your own instruction file that the host reads (`AGENTS.md` for Codex, `CLAUDE.md` for Claude Code). The skill gives your instructions precedence over the installed default, and the setting survives skill updates.

```text
For the decision-interview skill, use the reply policy `after 2 minutes`.
```

You can also edit `Default reply policy` in the installed [SKILL.md](skills/decision-interview/SKILL.md), but you have to repeat that edit whenever an update replaces the installed copy.

### When is it clear enough?

Assess the intended next action: its outcome, scope, and consequential constraints must be specific,
and choices that would change it must be settled or explicitly delegated.
For a concrete plan, walk through one representative choice and its observable result.
If the answers still allow materially different outcomes, ask what distinguishes them.
Remaining unknowns must have a bounded treatment that permits that action, or affect only later work.
For example, a performance experiment can be ready while launch remains blocked on its results.
A stop request, exhausted budget, or missing evidence can also end the interview; distinguish
work that can proceed from work that remains blocked.

### Execution authority examples

- After “discussion only,” choosing “Save draft” as a button label records a decision. That choice alone does not authorize a file edit.
- “Now change the button label in `index.html` to Save draft” during the interview authorizes that edit. So does earlier permission to edit that file once the label is settled. Do not ask for the same approval again. Local editing permission does not itself include publication or deployment.

Apply new execution requests, restrictions, and withdrawals; ask only about a material boundary
that remains unclear. Valid user instructions and the host's governing rules and permissions
determine authority; the skill does not grant it.

## Examples

Use this skill when you want an interview to develop an idea or examine a plan.
Ordinary factual questions, code reviews, and fully specified edits should remain those tasks.
Changing the task or asking to stop ends interview mode.

**Develop an idea**

```text
$decision-interview I want a personal reading tracker.
Help me clarify the problem through questions.
```

**Examine a plan**

```text
$decision-interview Review this migration plan through questions.
Focus on downtime and recovery conditions. Do not implement it yet.
```

For example, if one of 100 records fails validation, what should the operator see?

1. **Hold the batch.** The old data stays in use until the error is fixed. The operator can reconcile one batch, but the other 99 records must wait.
2. **Apply the 99 valid records.** They become usable immediately. The operator has to retry the held record later and check that it was included.

**Set depth and delegation**

```text
$decision-interview Ask about the choices that could change the outcome.
Use your judgment for UI details, and let us defer what I cannot answer.
```

**Revise a decision during an interview**

```text
I want to change the offline-only decision: online connections are allowed.
Revisit the storage choice that depended on it, but keep CSV export.
```

**End a long interview**

```text
Stop the questions here. Summarize the key decisions and unresolved issues,
including which next steps remain blocked.
```

In Claude Code, replace the initial `$decision-interview` to match your install: `/decision-interview` for a copied skill folder, or `/decision-interview:decision-interview` for the plugin.
In a claude.ai chat, type `/` or select the **+** button, choose the skill from the menu, and enter the rest of the prompt without the initial command.
A command-free request such as “review my plan through questions” depends on a host configuration
that permits natural-language selection. Installation alone does not prove selection.

## Install

Copy the entire [skills/decision-interview](skills/decision-interview) directory.
[SKILL.md](skills/decision-interview/SKILL.md) contains the instructions;
`references/timed-replies.md` contains the timed-reply procedure;
`agents/openai.yaml` contains Codex display metadata and invocation policy.
The installed skill does not require scripts or development packages.

| Host | Project scope | User scope | Explicit invocation |
|---|---|---|---|
| Codex CLI / IDE | `.agents/skills/decision-interview/` | `~/.agents/skills/decision-interview/` | `$decision-interview` |
| Claude Code | `.claude/skills/decision-interview/` | `~/.claude/skills/decision-interview/` | `/decision-interview` |

Download or clone this repository and run one of these new-install commands.
The examples below start at the repository root; from another directory, use the script's absolute path.
Source files are resolved relative to the script, so a downloaded ZIP works without Git.
The default destination is the user-level Codex directory. Install in the environment running the host,
especially when using both Windows and WSL.

**Bash — macOS / Linux / WSL**

Run the [installer](scripts/install.sh) with Bash; do not source it.

```bash
bash scripts/install.sh
```

For Claude Code, use `bash scripts/install.sh "$HOME/.claude/skills/decision-interview"` instead.
For project scope, pass that project's `.agents/skills/decision-interview` or `.claude/skills/decision-interview`
path as the argument. Relative destinations are resolved from the caller's working directory.

**PowerShell — Windows PowerShell 5.1 / PowerShell 7**

Run the [installer](scripts/install.ps1) with `&`; do not dot-source it.

```powershell
& .\scripts\install.ps1
```

For Claude Code, use `& .\scripts\install.ps1 -Destination (Join-Path $HOME ".claude/skills/decision-interview")` instead.
Use `-Destination` for project installations too. Relative destinations use the current PowerShell location.

Both scripts refuse existing files, directories, and symbolic links, including dangling links.
They require `SKILL.md`, `agents/openai.yaml`, and `references/timed-replies.md` before copying
and report success only when all three copied files match their sources. On a copy or verification failure, cleanup removes
only the incomplete installation or staging directory created by that invocation. It does not
remove a pre-existing destination or one claimed first by another installation process.
If cleanup fails or the process is forcibly terminated, inspect any remaining path before retrying.
Parent directories are retained. Host settings, caller variables, and the current directory are unchanged.

### Plugin — claude.ai / Claude Code

The repository is also a marketplace that holds one plugin. Use it instead of copying the folder to receive changes from `main`.

- **claude.ai**: On the [plugins page](https://claude.ai/customize/plugins), select **Add → Add marketplace**, enter `22nsuk/decision-interview`, and add the plugin. Turn on **Sync automatically** for the marketplace to receive changes without further steps, or use **Check for updates**. The plugin also syncs to Claude Code signed in to the same account. In a terminal, this requires [v2.1.273 or later](https://code.claude.com/docs/en/plugins/loading) and happens the next time you start Claude Code.
- **Claude Code only**: Run the commands below. This install stays on that computer and is not added to your claude.ai account. To use the plugin in both, add it on claude.ai.

```text
/plugin marketplace add 22nsuk/decision-interview
/plugin install decision-interview@decision-interview
```

Auto-update is off by default for a marketplace you add in Claude Code. Turn it on for this marketplace in the **Marketplaces** tab of `/plugin`, or update from your shell:

```bash
claude plugin update decision-interview@decision-interview
```

Either way, run `/reload-plugins` to apply the update in an open session. New sessions load it directly.
The plugin declares no `version`, so each new commit counts as a new version. Use `metadata.version` to identify the skill revision.

Confirm that the new plugin works in the way that fits your environment:

- **Claude Code**: Invoke it with `/decision-interview:decision-interview`. If an earlier copied skill folder is still installed, `/decision-interview` runs that copy instead of the plugin, so do not use it to check the new install. See the [official command-name rules](https://code.claude.com/docs/en/skills#how-a-skill-gets-its-command-name).
- **claude.ai**: In a chat, type `/` or select the **+** button and choose the [plugin's skill](https://support.claude.com/en/articles/13837440-use-plugins-in-claude). A skill you uploaded earlier has the same name, so use the [plugin name shown in the `/` menu](https://claude.com/docs/plugins/overview#use-a-plugin) to check that the entry belongs to this plugin. Type `decision-interview:decision-interview` to narrow the list.

After confirming, remove only the duplicate **in the same environment**. If you installed it only in Claude Code, keep the skill you uploaded to claude.ai; deleting it removes the skill there.

### After copying and when updating

- Confirm the installed layout: `SKILL.md`, `agents/openai.yaml`, and `references/timed-replies.md` at those relative paths under the destination, without an extra nested skill directory.
- Check the host's skill list and selected path, including competing copies with the same name.
- Check the invocation policy below and invoke the skill. Discovery, selection, and behavior are distinct checks.
- Before updating, compare the full `metadata.version` in the installed `SKILL.md` with the latest version in [CHANGELOG.md](CHANGELOG.md). Versions use `YYYY.MM.DD.N` (Asia/Seoul), starting at `N=1` for each date and incrementing for each further published skill revision that day. A missing marker denotes an older, unversioned copy.
- The version identifies the revision of the skill body, not the integrity of the whole installation. Compare the entire installed skill directory with the matching source, accounting for intentional local overrides; copy the entire directory when updating.
- If you edited the installed copy, decide what to preserve, such as the invocation setting, and back it up before replacement. The new-install commands deliberately do not overwrite an existing installation.

## Invocation policy

| Host / setting | Command-free selection | Explicit invocation |
|---|---|---|
| Shipped Codex policy: `allow_implicit_invocation: false` | Disabled | Enabled |
| Codex installed copy changed to `true` | Description-based selection allowed | Enabled |
| Claude personal/project skill: `on` or no override | Description-based selection allowed | Enabled |
| Claude: `user-invocable-only` | Disabled | Enabled |

Codex policy lives in [agents/openai.yaml](skills/decision-interview/agents/openai.yaml).
To opt into natural-language selection, change the setting to `true` in your installed copy.
Repeat that change after an update replaces the installed copy.
The distributed default remains explicit invocation.

Claude Code's `/skills` menu labels the explicit-only state **`user-only`**.
Its persisted value in `.claude/settings.local.json` is **`user-invocable-only`**.
Merge this entry with existing settings instead of replacing the file:

```json
{
  "skillOverrides": {
    "decision-interview": "user-invocable-only"
  }
}
```

`name-only` exposes only the name, so it cannot test selection from the description;
`off` hides the skill. These overrides apply to personal/project skills, not plugin skills.
The installation commands do not change host settings.

Official references: [Agent Skills specification](https://agentskills.io/specification),
[Codex skills and policy](https://learn.chatgpt.com/docs/build-skills),
[Claude skill overrides](https://code.claude.com/docs/en/skills#override-skill-visibility-from-settings).
Checked on 2026-11-22.

## Handoff and next action

The default output is a concise handoff in chat: goal and scope, decisions and reasons,
facts versus proposals, exact constraints, unresolved items and resolution conditions,
and the next action with its existing authorization boundary.
Passwords and API keys are excluded; personal information is limited to what the next task needs.
An existing specification may be updated when that write is already in scope.

For another conversation or skill, provide the handoff and accessible evidence, then state the next task:

```text
Use the handoff below to write a plan.
Preserve confirmed conditions and do not turn open items into settled assumptions.
This step authorizes planning only, not implementation or external publication.
[Handoff]
```

If implementation was already authorized, sufficiently specified work may continue.
Receiving a handoff does not grant new permission. No particular downstream skill or file storage is required.

## Validation

Development checks require Python 3.11+ and Git.
From the repository root, in an isolated Python environment:

```text
python -m pip install -r requirements-dev.txt
skills-ref validate skills/decision-interview
python -X warn_default_encoding -W error::EncodingWarning scripts/validate.py
python -X warn_default_encoding -W error::EncodingWarning -m unittest discover -s tests
```

[GitHub Actions](.github/workflows/validate.yml) checks the skill format, Codex metadata,
evaluation JSON Schema, and validator regression tests on Ubuntu and Windows.
It disables Python UTF-8 mode, records the locale encoding, and treats implicit-encoding
warnings as errors in repository validation and tests. The Ubuntu job runs [Bash installation tests](tests/test_install.sh).
Windows runs [PowerShell installation tests](tests/test_install.ps1) under both PowerShell 7 and
Windows PowerShell 5.1. They exercise the actual scripts for copied contents, existing and competing
destination preservation, missing required files, copy-failure cleanup and retry, and caller state.
Rerun them with `bash tests/test_install.sh`, `pwsh -NoProfile -File tests/test_install.ps1`,
or `powershell -NoProfile -File tests/test_install.ps1` as appropriate.
Native macOS execution is not included in this CI.

Pushes and pull requests check local documentation links. External links run only through
Actions **Run workflow** (`workflow_dispatch`), so external outages or rate limits cannot
fail ordinary commit CI. A manually requested external-link check still fails on broken links.

The [evaluation guide](evals/README.md), [35 cases](evals/cases.json), and
[JSON Schema](evals/cases.schema.json) are outside the installed skill.
CI does not converse with models or test natural-language activation.
Actual routing, retention, and question quality need recorded host trials.
Structural validation alone does not establish improved performance or permission isolation.

## Design sources

The interview instructions were written for this repository's scope.
These projects informed the design; they are not runtime dependencies.

| Source | Design contribution |
|---|---|
| [Ouroboros interview](https://github.com/Q00/ouroboros/blob/efedf17ec1f8a12c95e2f44e74001a785917b17a/skills/interview/SKILL.md) · [Seed Closer](https://github.com/Q00/ouroboros/blob/efedf17ec1f8a12c95e2f44e74001a785917b17a/src/ouroboros/agents/seed-closer.md) | Facts versus choices, consequential uncertainty, meaningful closure |
| [Symposium](https://github.com/Q00/Symposium/tree/60037854824e369b004703de30877a6c88530f60) | Meaning, boundaries, interpretation, and restating goals |
| [Matt Pocock grilling](https://github.com/mattpocock/skills/blob/abeeaf95660ba9e8b7c753eb38f441ca707a8823/skills/productivity/grilling/SKILL.md) | Question order based on prerequisite decisions |
| [Superpowers brainstorming](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md) | Intent discovery, choice support, and delegated judgment |
| [Spec Kit clarify](https://github.com/github/spec-kit/blob/a4d571229e164e440f8950cac034607bae7b7518/templates/commands/clarify.md) | Question selection and carrying answers into requirements |
