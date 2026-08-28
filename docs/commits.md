# Commit Policy

Every commit in an ODISSEI ingestion repository uses the Conventional Commits
header format:

```text
<type>(optional-scope)[optional-!]: <lowercase description>
```

The description starts with a lowercase letter or digit, contains no newline,
and is at most 72 characters. Use the optional scope only when it makes the
affected component clearer.

## Allowed types

- `feat` introduces user-visible or externally consumable behavior.
- `fix` corrects defective behavior.
- `docs` changes documentation or descriptive metadata only.
- `refactor` changes implementation without changing behavior.
- `perf` improves measured performance.
- `test` adds or corrects tests without changing production behavior.
- `build` changes dependencies, packaging, or build configuration.
- `ci` changes continuous-integration or delivery automation.
- `chore` performs focused maintenance not covered by another type.
- `revert` reverses an earlier commit.

## Breaking changes

Place `!` immediately before the colon when consumers must make a coordinated
change:

```text
refactor(contracts)!: replace the dataset revision envelope
```

The commit body explains the incompatible behavior and provides the migration
path. A breaking change requires a major version decision before release.

## Examples

```text
feat(harvester): add oai resumption checkpoints
fix(transformer): preserve empty controlled terms
docs(metadata): publish project metadata
test(mapper): cover missing dataverse fields
build: enforce strict python quality
```

## Processing impact

Commit type and software version do not determine whether datasets require
reprocessing. Each processing component maintains a separately reviewed
`content_affecting` version or release identifier. Documentation, observability,
packaging, and internal maintenance changes can therefore produce a new software
release without invalidating unchanged dataset results.

When behavior changes generated dataset content, the change must explicitly
advance the relevant processing identifier. Provenance records both the software
release and content-affecting identifier.

## Enforcement

The repository validator applies the ODISSEI header restrictions. Commitizen
provides an independent Conventional Commits syntax check. Pull-request CI
validates every commit in the proposed range rather than accepting only a valid
pull-request title.
