# ADR-005: in chemico is NAMHub's own; NAMO has no such branch

Status: accepted for NAMHub LinkML v2.0 (2.0.0-dev). Measured 2026-11-08.

## Context

NAMHub's NAMKindEnum has a value `in_chemico_system`, a cell-free chemical or biomaterial
measurement system (`specs/ndhcc/ndhcc_isa.yaml`, NAMKindEnum). The v1 `NAMOBinding` names
InChemico as a top-level NAMO category.

The corrected NAMO build has 56 classes. Its model branches are CellularSystem (with Organoid),
MicrophysiologicalSystem, InSilicoModel and AnimalModel. The word chemico does not occur in the
file. NAMO has no in chemico branch, and a project decision keeps in chemico as NAMHub's own
rather than asking for one.

NAMKindEnum also has `composite_nam`, a NAM made of other NAMs; NAMO has no class for it either.

## Decision

1. The registry entry NM-006 maps `NAMKindEnum.in_chemico_system` to nothing (`no_mapping`) and says
   that the kind is NAMHub's own. The entry NM-007 does the same for `composite_nam`.
2. A NAMHub record of these kinds carries no NAMOClassBinding. Nothing is bound to the nearest
   NAMO class (NAMModel) in its place.
3. If NAMO later adds a branch, a new registry entry is made against the new pin; this one is not
   edited to point at it.

## Consequences

- Queries across NAMHub and NAMO leave in chemico NAMs out of any NAMO class. That is a recorded
  loss, not an error.
- The NAMO expert may revisit the decision at the v2.0 freeze; both entries are machine_proposed.

## Evidence

- NAMKindEnum has 7 values; 5 map to a NAMO class (NM-001 to NM-005), 2 are no_mapping (NM-006,
  NM-007).
- 0 lines of the corrected `namo.yaml` contain the word chemico (case-insensitive search).
- Registry entries NM-006 and NM-007, each with a positive fixture (no_mapping admitted) and a
  negative fixture (a binding to NAMModel refused).
