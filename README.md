# engineering-rules

The engineering constitution as short rules files that an agent loads on every task. Each line names a file, a command, a path or a number.

| File | Applies to |
|---|---|
| [rules/core.md](rules/core.md) | every project |
| [rules/jvm.md](rules/jvm.md) | JVM services and REST APIs |
| [rules/web.md](rules/web.md) | TypeScript and web apps |

## Using it in a project

Vendor the repo as a git subtree and import the files that apply from the project's `CLAUDE.md`:

```bash
git subtree add --prefix docs/rules https://github.com/prule/engineering-rules.git main --squash
```

```markdown
@docs/rules/rules/core.md
@docs/rules/rules/web.md
```

Pull updates with `git subtree pull` and the same arguments. Never edit the vendored copy; change this repo instead.

## Why this shape

Experiments with Claude Code found that about 1,000 words of concrete rules did everything a 22,000-word set of pages did, on a JVM service and a React PWA, for 15–16% less. A rule written as a summary ("Renovate, as a role") was ignored. The same rule written as a file to create ("`renovate.json` with `config:recommended`") was followed every time.

The longer pages, with the reasoning behind each rule, stay in [prule/principles](https://github.com/prule/principles).

## Tasks

`./run test` and `./run verify` shellcheck the run script. The other standard tasks do not apply here.
