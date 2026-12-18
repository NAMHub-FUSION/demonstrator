# ADR-002: the frozen v1 namo prefix is a recorded defect; v2.0 uses full IRIs

Status: accepted for NAMHub LinkML v2.0 (2.0.0-dev). Measured 2026-11-08.

## Context

The v1 core declares the prefix `namo` as `https://github.com/monarch-initiative/namo/`
(`specs/ndhcc/ndhcc_core.yaml` line 43). NAMO's own namespace is
`https://w3id.org/monarch-initiative/namo/`. The GitHub form is the address of the repository, not
the namespace of the ontology, so a CURIE `namo:Organoid` written against the v1 prefix names an IRI
that is not NAMO's Organoid.

The GitHub form is also carried by copies of the v1 core: the 1.2.0 projected CURATOR schema
(`releases/sage-projection/1.2.0/curator-linkml/namhub.yaml` line 10), a flat demo copy
(`demos/sage-workflow/metadata/schema/_flat/ndhcc_core.yaml` line 43) and the projection
catalogue. The v1 trees are sha256-pinned by their release records and tests, so the prefix cannot
be corrected there without a new release.

Measured with the pinned tooling (linkml 1.9.4, linkml-runtime 1.9.5):

- A bridge that redeclares `namo` to the w3id form, and a bridge that declares `NAMO` to it, are
  both overridden by the v1 prefix: SchemaView prints that the namespace "is already mapped" and
  keeps the GitHub form for both spellings; `expand_curie` returns the GitHub form.
- gen-owl, given a class with `exact_mappings: [namo:Organoid]` under either redeclaration, emits
  `https://github.com/monarch-initiative/namo/Organoid`.
- A full IRI under `https://w3id.org/monarch-initiative/namo/` is emitted unchanged.

(The design recorded that a redeclaration expands correctly in SchemaView. This build measured the
override above; the decision is the same and the evidence is stronger.)

## Decision

1. The defect stays in the frozen v1 release, recorded here and not edited.
2. In v2.0 modules, a NAMO class is written as a full IRI under
   `https://w3id.org/monarch-initiative/namo/` and never as a CURIE. No v2.0 module declares a
   `namo` or `NAMO` prefix.
3. The check refuses a v2.0 module that declares such a prefix (BR-04) and a compiled OWL that
   holds any NAMO reference outside the w3id namespace (BR-05).

## Consequences

- The GitHub-form prefix remains declared in the compiled entry through the frozen import. It is
  only a declaration; the compiled OWL of the bridge entry holds 0 references to it.
- A later release of v1 that corrects the prefix would make this ADR historical; the checks would
  then still hold.
- v1's `NAMOBinding` pattern `^NAMO:\d+$` is a different, CURIE-shaped identifier scheme that no
  record uses (ADR-006).

## Evidence

- `specs/ndhcc/ndhcc_core.yaml` line 43: `namo: https://github.com/monarch-initiative/namo/`.
- Occurrences of `namo:` or `NAMO:` in `specs/ndhcc`: 3 (the prefix, the pattern and a description
  in `ndhcc_isa.yaml`); in `specs/ndhcc_v2`: 0; in `records/`: 0 (8 files).
- Trial with `namo` and with `NAMO` redeclared in a bridge: both emit the GitHub form.
- Compiled OWL of the bridge entry: 0 NAMO references.
