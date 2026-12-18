# ADR-006: v1 NAMOBinding is superseded by NAMOClassBinding for v2.0 data

Status: accepted for NAMHub LinkML v2.0 (2.0.0-dev). Measured 2026-11-08.

## Context

v1 binds a NAM to NAMO with `NAMOBinding` (`specs/ndhcc/ndhcc_isa.yaml` lines 845 to 868), reached
by the slot `NAM.namo_binding` (lines 819 to 822). Its identifier `namo_term` has the pattern
`^NAMO:\d+$`, a CURIE with digits that no NAMO class has: NAMO names its classes by words under
`https://w3id.org/monarch-initiative/namo/` (for example Organoid). Its top-level categories are
InVitroBiological, InSilico and InChemico, none of which is a class of NAMO (ADR-005). It carries no
pin of the NAMO build.

No record uses it. `records/` holds 8 files and 0 occurrences of `namo_binding`, `NAMO:` or
`namo:`; the production, synthetic and development files hold none either.

The v1 trees are frozen and sha256-pinned, so the class cannot be edited.

## Decision

1. `NAMOClassBinding` (in `specs/namhub_v2/namhub_namo_bridge.yaml`) is the binding class for v2.0
   data. It names the NAMO class by its full IRI (pattern
   `^https://w3id\.org/monarch-initiative/namo/[A-Za-z]+$`), carries the NAMO pin, a relation from
   `NAMOBindingRelationEnum` that is never an equivalence, the submitted value, the assertion
   method, the review state and the time.
2. v1's `NAMOBinding` and `NAM.namo_binding` stay in the frozen release as they are. v2.0 data does
   not use them.

## Consequences

- No migration of data is needed, because no record uses the old class.
- A reader of v1 files sees two binding classes in the compiled entry. Only `NAMOClassBinding` is
  for new data.
- Which NAMHub classes carry a `NAMOClassBinding` is decided by the model-records unit; this unit
  defines the class and the registry only.

## Evidence

- `ndhcc_isa.yaml` lines 819 to 822 and 845 to 868.
- 0 occurrences of `namo_binding`, `NAMO:` and `namo:` in `records/`; 0 in `specs/ndhcc_v2`.
