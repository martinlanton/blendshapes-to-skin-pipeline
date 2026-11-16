# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**blendshapes-to-skin-pipeline** turns facial blendshapes into a skinned rig by calling two solver
packages in order:

1. `facial_joints_layout` (repository `facial-joints-layout`) optimizes the rigger's joint layout:
   joint placement, then joint count.
2. `metacompskin` (repository `meta-compskin`) compresses the blendshapes into skinning on that layout
   with `CompressedSkinningSolver`.

This repository is an implementation, not research: it holds the calls, the data hand-offs between the
solvers and the tooling around them. Solver logic belongs in the solver packages; if the pipeline needs
something a solver does not offer, add it there and call it from here through the solver's public API.
There is no paper in this repository; the method papers live with the solvers.

The target is Maya-style 4x4 joint matrices; judge results by vertex positions after skinning.

## Dependencies

Both solver packages are installed from their Git repositories (direct references in
`pyproject.toml`), so `pip install` of this package installs them too. Pin each to a release tag once
it has one; a branch reference is only for packages that have not been released yet.

## Commands

```bash
pip install -e ".[dev]"          # development install (fetches the solver packages)
pytest                           # all tests
ruff format .                    # format
ruff check --fix .               # lint and auto-fix
mypy src/                        # type checking
```

## Source layout

`src/blendshapes_to_skin_pipeline/`, tests in `tests/`.

## Testing

### TDD (Test-Driven Development)

Follow the **Three Laws** strictly:
1. Write no production code until you have a failing test
2. Write no more test code than sufficient to fail
3. Write no more production code than sufficient to pass

**Cycle**: Red → Green → Refactor. Always show the failing test first, then minimal passing code, then cleanup.

**FIRST principles**: Tests must be **F**ast, **I**ndependent, **R**epeatable, **S**elf-validating, **T**imely.

**Structure**: Arrange-Act-Assert, every test. Test names describe what is being tested. Tests target the
highest-level API possible. Never disable a failing test — fix it. Pipeline tests check the hand-offs
between solvers on small synthetic data; the solvers' own behaviour is tested in their repositories.

## Code Quality Principles

- **Incremental progress**: small changes that pass tests
- **Clear intent over clever code**: be boring and obvious
- **Naming**: intention-revealing names; nouns for classes, verbs for functions; no single-letter names
  except loop variables. Name things after what they do, never after plan or ticket codes.
- **Functions**: small, one thing, one level of abstraction; ≤2 arguments preferred; no side effects;
  Command Query Separation
- **Comments** explain why, not what; prefer extracting a named function over a comment
- **Errors**: exceptions with context, never error return codes; never return or pass `None` for errors
- **Python**: type hints on every signature; Google-style docstrings on every public class, method and
  function (enforced by Ruff); f-strings; `@dataclass` for data containers
- No premature optimization; stop after 3 failed attempts and reassess

## Git Workflow

Conventional Commits (`feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `chore`):

```
<type>(<scope>): <short summary>

<detailed description>
```

Branches: `feature/`, `bugfix/`, `hotfix/`, `refactor/`, `docs/` + short description.

## Before committing

- [ ] `pytest` — all tests pass
- [ ] `ruff format .` and `ruff check .` — clean
- [ ] `mypy src/` — clean
