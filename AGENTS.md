# Agent Guide for `cadbuildr-analysis`

Shared structural analysis primitives and backend interfaces for CADbuildr

## Working in This Library

- Read [`SKILL.md`](SKILL.md) first for domain conventions, coordinate frames, mating interfaces, and usage recipes.
- **Package modules**: `cadbuildr/analysis/`, `cadbuildr/analysis_core/`.
- **Shared interfaces & reuse**: Expose vendor-neutral base classes, anchor coordinate frames (`+Z` outward face normal), and typed `Interface` / `@mate_rule` contracts so `vendor-*` catalogs and downstream CAD projects can subclass or mate parts without duplicating geometry. Reuse fasteners, bearings, bolt circles, and catalog primitives from `cadbuildr-stdlib`.
- **Part registration**: Register public parts with `@part(...)` so the CADbuildr Hub catalog indexes categories, parameters, and examples.
- **Documentation & hygiene**: Describe what the library provides and how to use it in the present tense. Never write changelog, migration, or genealogy notes or internal platform tooling references into descriptions, READMEs, skills, or docstrings.
- **Verification**: Run `uv run pytest` (or `python -m unittest`) and verify example `show()` views build cleanly without geometric interference before pushing or tagging a release.

## Package rules

- Geometry comes from the DAG, never re-drawn.
- No shape-specific builders, part-name or node-id branching in reusable code.
- Analysis model is SI (m, N, Pa); CAD inputs are mm, converted only in `interop/`.
- Fail loudly with named errors (`SingularModelError`, `UnknownLoadCaseError`, ...).
- State solver scope: the OpenSees backend assembles beams, 4-node shells and 8-node bricks (bricks not mixed with the other two).
- Every solved example checks equilibrium (`check_equilibrium`), not only formulas.
- Closed-form benchmarks live in tests/examples, never in the generic pipeline.
