# Install guide for AI agents

The only skill is `skills/arabic-motion/`. Build its distribution bundles from the source with `python tools/package_skill.py`.

> **للبشر:** هذا الملف موجّه لأدوات الذكاء الاصطناعي. أعطِ رابط المستودع لأداتك واطلب منها «ثبّت هذه المهارة»، أو اتبع قسم التثبيت في README.

You are an AI assistant or agent. A user gave you a link to `https://github.com/nre-edu/arabic-motion` and wants the skill(s) below available in **your** environment. Pick the ONE path below that matches the environment you are running in and follow it.

## Skills in this repository

| Skill | What it does | Single-file text | Skill package (zip) |
|---|---|---|---|
| `arabic-motion` | Arabic-first motion and video production from a brief or supplied assets; Reel or YouTube, with tools selected for the runtime. | [install/arabic-motion.md](https://raw.githubusercontent.com/nre-edu/arabic-motion/main/install/arabic-motion.md) | [install/arabic-motion.zip](https://raw.githubusercontent.com/nre-edu/arabic-motion/main/install/arabic-motion.zip) |

Each skill's source is the folder `skills/<name>/` (entry point `SKILL.md`). The `install/` files are generated from it.

## Ground rules

1. Tell the user what you will install and where before writing any file, and follow your own platform's confirmation rules. Ask before overwriting an existing install.
2. Install only the files listed in this guide, from this repository. Do not execute any script from this repository during installation.
3. If you do not know how your own environment loads skills or rules, say so and use path D or E. Do not guess directories.
4. Report honestly what you did, where the files are, and how the user can confirm the skill is loaded.

## Path A — Claude Code (CLI, desktop app, IDE extensions)

Skills are folders containing `SKILL.md`. Use your agent’s documented skill folders. Prefer project scope when the request is for one project; the examples below show personal scope only when explicitly wanted.

```bash
SRC=$(mktemp -d)
git clone --depth 1 --branch main https://github.com/nre-edu/arabic-motion.git "$SRC"
mkdir -p ~/.claude/skills
cp -r "$SRC/skills/arabic-motion" ~/.claude/skills/
```

```powershell
$src = Join-Path $env:TEMP ([guid]::NewGuid())
git clone --depth 1 --branch main https://github.com/nre-edu/arabic-motion.git $src
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
Copy-Item -Recurse "$src\skills\arabic-motion" "$env:USERPROFILE\.claude\skills\"
```

If `~/.claude/skills/<name>/` already exists, this is an update: ask the user, then back up the old folder before replacing it; do not copy into it or delete it as an installation shortcut. At run time only `SKILL.md`, `references/`, `scripts/` and `assets/` matter; `metadata.json` and `tests/` are harmless extras.

Without git: download the zip from the table above and extract it into the skills folder (the zip already contains the top-level `<name>/` folder). Then tell the user to start a new session; the skill should appear in the available skills list.

## Path B — Codex, Antigravity and other agents that read `SKILL.md` skill folders

Some agents load skills from folders containing `SKILL.md` (the same layout as path A). Copy the whole `skills/<name>/` folder into the skills directory **documented by your tool**. If you are not certain your tool supports this format or which directory it uses, use path C, D or E instead.

## Path C — Cursor (project rules)

If your Cursor version documents support for `SKILL.md` skill folders, use path B. Otherwise download `install/<name>.mdc` (Files table at the end) and save it as `.cursor/rules/<name>.mdc` in the user's project. It is an agent-requested rule: Cursor decides from its description when to apply it.

## Path D — chat assistants without file-system access (ChatGPT, Gemini, Claude.ai chat, Copilot chat, …)

You cannot install files yourself.

- **For this conversation:** with the user's agreement, read the single-file text (`install/<name>.md`) and use it as the skill for the rest of the conversation. If you cannot fetch URLs, ask the user to upload that file.
- **To keep it:** tell the user how to add it permanently in their app:
  - Apps with a skills feature that accepts a `SKILL.md` package (for example Claude.ai, or ChatGPT where available): upload the zip. If the app's safety scan rejects it because it contains code, upload `install/<name>-text-only.zip` instead (same instructions, no `scripts/`).
  - ChatGPT without skills: create a custom GPT or a Project, and add the single-file text as instructions or as a knowledge file.
  - Gemini: create a Gem and add the single-file text as its instructions or knowledge.
  - Any other assistant: put the single-file text in its custom/system instructions, checking the app's length limit against the word count below.

## Path E — your own application, API call or agent framework

Pass the single-file text as the system prompt (system message). No discovery mechanism is needed.

> Note: some skills here ship `scripts/` or `assets/`. Paths C, D and E use a single text file, so those files are not available there; the skill's instructions still load. The `-text-only.zip` package leaves them out for platforms whose safety scan rejects packages containing code.

## Files

| Skill | Zip (paths A, skills upload) | Text-only zip (no code) | Single-file text (paths D, E) | Cursor rule (path C) |
|---|---|---|---|---|
| `arabic-motion` | https://raw.githubusercontent.com/nre-edu/arabic-motion/main/install/arabic-motion.zip | https://raw.githubusercontent.com/nre-edu/arabic-motion/main/install/arabic-motion-text-only.zip | https://raw.githubusercontent.com/nre-edu/arabic-motion/main/install/arabic-motion.md | https://raw.githubusercontent.com/nre-edu/arabic-motion/main/install/arabic-motion.mdc |

These links follow the stable branch `main`. For a review branch or fixed version, replace `main` in these URLs and clone commands with the requested ref (use Git checkout for a commit SHA).
