# ADR-004: NAMHub ModelSystem is not NAMO ModelSystem

Status: accepted for NAMHub LinkML v2.0 (2.0.0-dev). Measured 2026-11-08.

## Context

Both schemas define a class `ModelSystem`.

- NAMHub (`specs/ndhcc/ndhcc_isa.yaml` line 890): a biological model system under NAMSystem, that
  is a cell line, primary cells, an organoid, a tissue slice, an assembloid or a multi-tissue
  construct. A computational model is not a NAMSystem; it is Software and is reached from a NAM
  through `uses_software`.
- NAMO (`specs/namhub_v2/namo_corrected/namo.yaml` line 245): an abstract class under NamedThing and
  the root of all model kinds. Its subclasses include AnimalModel and NAMModel, and NAMModel holds
  the cellular, microphysiological and in silico branches.

NAMO's ModelSystem therefore contains in silico and animal models that NAMHub's does not, and
NAMHub's ModelSystem is a material system that NAMO places under its CellularSystem and
MicrophysiologicalSystem branches. The extensions overlap and neither contains the other.

## Decision

The registry entry NM-008 maps NAMHub `ModelSystem` to NAMO `ModelSystem` as `skos:relatedMatch`
only. owl:equivalentClass and skos:exactMatch are not used. The pairing is for navigation and review
and licenses no inference.

## Consequences

- A query or load must not widen a NAMHub ModelSystem to the NAMO root or narrow the NAMO root to
  a NAMHub ModelSystem.
- The kind of a NAMHub NAM reaches NAMO through NAMKindEnum (NM-001 to NM-007), which is finer than
  the class pairing.
- The shared class name is one of the five recorded collisions (ADR-001).

## Evidence

- NAMHub ModelSystem: `ndhcc_isa.yaml` line 890, `is_a: NAMSystem`. NAMO ModelSystem:
  `namo.yaml` line 245, `abstract: true`, `is_a: NamedThing`.
- Registry entry NM-008, with a positive fixture (related match admitted) and a negative fixture
  (an exact match refused).
