# Design/planning docs

`pyobs-gemini` has no specs of its own yet. Cross-repo docs that concern it live in `pyobs-core`'s `specs/` tree,
each tagged with a `Repos:` line naming every repo it concerns.

## Specs in pyobs-core

- `pyobs-core/specs/design/derotator-irotation.md` and `pyobs-core/specs/plans/2026-12-21-derotator-irotation.md`:
  what the `IRotation` angle means for tracking rotators, Gemini's `set_rotation()` while tracking. **proposed**
  (Repos: pyobs-core, pyobs-brot, pyobs-gemini)
