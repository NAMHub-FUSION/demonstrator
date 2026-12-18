# ADR-008: v2 subclasses sit beside the frozen v1 classes and carry their own class IRIs

Status: accepted for NAMHub LinkML v2.0 (2.0.0-dev). Measured 2026-11-08.

## Context

The v1 trees (`specs/ndhcc`, `specs/ndhcc_v2`) are frozen and sha256-pinned. NAMHub v2.0 needs
Investigations, Studies, Assays and Datasets with more attributes than v1 gives them.

Two measured behaviours of the tooling decide how:

- A class redefined in an importing schema replaces the imported class whole. The imported
  attributes are lost, so a redefinition of `Study` would silently remove every v1 attribute.
- Two classes that share a class IRI merge into one OWL class, so a subclass that reuses its
  parent's IRI cannot be told from the parent.

## Decision

1. A v2 class never redefines a v1 class. It is a subclass of the v1 class, with its own name
   and its own `class_uri`: `LandscapeSourceVersion`, `NAMHubInvestigation`, `NAMStudy`,
   `NAMHubAssay`, `NAMHubDataset`.
2. No class of `namhub_isa_v2`, `namhub_model_records` or the NAMO layer has a v1 class name
   (MR-02 (a) and (b)).
3. Each v2 subclass is `rdfs:subClassOf` its v1 parent in the compiled OWL, and v1 `NAM` keeps
   exactly the named superclasses NamedThing and Provenanced (MR-03 (b) and (c)).
4. The frozen trees are untouched: their digests equal the `FROZEN` pins of
   `tests/namhub_v2/test_bridge.py` (MR-02 (c)).

## Measured

- Compiled OWL of the entry: v1 `NAM` has the named superclasses NamedThing and Provenanced;
  NAMStudy, NAMHubInvestigation, NAMHubAssay, NAMHubDataset and LandscapeSourceVersion each have
  exactly one named superclass, Study, Investigation, Assay, Dataset and LandscapeSourceFile.
- The compiled OWL holds 0 `owl:equivalentClass` triples.
- Frozen trees: `specs/ndhcc` 19 files, `specs/ndhcc_v2` 6 files, digests as pinned.

## Consequences

- Every v1 class, slot and record IRI is unchanged; v1 records remain valid under the entry.
- A query over `Study` returns the v2 NAMStudy records as well, which is the intent.
- A later change to a v1 parent is not possible in this tree; it needs a new v1 release.
