# NorthPeak Pricing Service — project memory

Claude Code loads this file automatically when started from this folder. It is
an **index**, not a rulebook: the rules live in small modules below.

## The project in three lines

A Python library that prices a NorthPeak order — member tier discount, then
shipping, then the final total. Library in `src/northpeak/`, tests in
`src/tests/`. Money is `Decimal`, never `float` (see the money rules).

## Rule modules

@.claude/rules/style.md
@.claude/rules/testing.md
@.claude/rules/money.md

Each module is small and owns one topic. Adding a fourth topic means adding one
file and one `@` line here — nothing else changes, and the module can be
reviewed on its own in a pull request.

## Memory hierarchy

Claude Code merges memory from several places. **The more specific level wins
on conflict:**

| Level    | File                   | Applies to    |
|----------|------------------------|---------------|
| User     | `~/.claude/CLAUDE.md`  | every project |
| Project  | `./CLAUDE.md`          | this repo     |
| Imported | `@.claude/rules/*.md`  | inlined above |

A rule that is about **how you personally like to work** belongs at the user
level. A rule that is **true of this codebase** belongs here or in a module.

## Configuration in this repo

| What            | Where                              | How it fires              |
|-----------------|------------------------------------|---------------------------|
| Memory          | this file + `.claude/rules/`        | loaded at startup         |
| Slash commands  | `.claude/commands/<name>.md`         | you type `/<name>`        |
| Skills          | `.claude/skills/<name>/SKILL.md`     | description matches intent|

Never put a credential in any of these files — they are all committed to git.
