# engineering-rules

The engineering constitution as short rules files that an agent loads on every task. Each line names a file, a command, a path or a number.

| File                                       | Applies to                                             |
| ------------------------------------------ | ------------------------------------------------------ |
| [rules/core.md](rules/core.md)             | every project, with no tool names                      |
| [rules/security.md](rules/security.md)     | every project, with a section per stack                |
| [rules/operations.md](rules/operations.md) | observability and resilience, with a section per stack |
| [rules/testing.md](rules/testing.md)       | tests, with a section per stack                        |
| [rules/docs.md](rules/docs.md)             | docs, ADRs and specs                                   |
| [rules/stack.md](rules/stack.md)           | backend, hosting, repo layout and offline defaults     |
| [rules/subsystems.md](rules/subsystems.md) | shared parts built once, such as idempotency and sagas |
| [rules/data.md](rules/data.md)             | repos with a database, with a section per stack        |
| [rules/jvm.md](rules/jvm.md)               | JVM services and REST APIs                             |
| [rules/web.md](rules/web.md)               | TypeScript and web apps                                |
| [rules/python.md](rules/python.md)         | Python projects and scripts                            |

## Using it in a project

`core.md` says what every repo needs (a formatter, a linter, null-safety, coverage) as roles. Each stack file names the tool that fills each role in its `## Tools` section.

Vendor the repo as a git subtree and import the files that apply from the project's `CLAUDE.md`:

```bash
git subtree add --prefix docs/rules https://github.com/prule/engineering-rules.git main --squash
```

```markdown
@docs/rules/rules/core.md
@docs/rules/rules/security.md
@docs/rules/rules/operations.md
@docs/rules/rules/testing.md
@docs/rules/rules/docs.md
@docs/rules/rules/stack.md
@docs/rules/rules/subsystems.md
@docs/rules/rules/data.md
@docs/rules/rules/web.md
```

Pull updates with `git subtree pull` and the same arguments. Never edit the vendored copy; change this repo instead.

## Why this shape

Experiments with Claude Code found that about 1,000 words of concrete rules did everything a 22,000-word set of pages did, on a JVM service and a React PWA, for 15–16% less. A rule written as a summary ("Renovate, as a role") was ignored. The same rule written as a file to create ("`renovate.json` with `config:recommended`") was followed every time.

The longer pages, with the reasoning behind each rule, stay in [prule/principles](https://github.com/prule/principles).

## Tasks

- `./run setup`: install the pinned tools and the git hooks. Needs uv and shellcheck.
- `./run test`: format with ruff and mdformat, then check. `./run verify` checks without rewriting.

`scripts/check_rules.py` checks the format of the rules files. These fail the build: a file that doesn't start with a heading, anything but `- ` bullets under a `## ` section, an empty section, a vague word (should, consider, try, ideally, e.g., etc., "as a role"), going over the word budget (1,200 for `core.md`, 350 for `jvm.md`, 300 for each other file), and a stack file that misses, repeats or invents a role from `core.md`'s list. A rule that names no file, command, path or number is reported as a warning for a reviewer to judge.
