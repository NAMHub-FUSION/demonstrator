# ADR-001: NAMO is compiled on its own and never imported

Status: accepted for NAMHub LinkML v2.0 (2.0.0-dev). Measured 2026-11-08.

## Context

NAMHub v2.0 refers to the New Approach Methodology Ontology (NAMO). NAMO is a LinkML schema
(`specs/namhub_v2/namo_corrected/namo.yaml`, the corrected build of upstream commit
ec7a5fe9e322240eb10f94f5f801976ee914902c) with 56 classes and 33 enums. The landed NAMHub v2
entry (`specs/ndhcc_v2/ndhcc_v2.yaml`) loads with 149 classes and 79 enums.

Two schemas that both define classes with the same names cannot share one namespace without
one of them winning. Measured by loading both with SchemaView:

- Class names defined in both: NamedThing, Study, Dataset, ModelSystem, QuantityValue (5).
- Slot names defined in both: assay_type, authors, cell_types, context_of_use, description, id,
  journal, material, metric_name, species, studies, threshold, title (13). The design counted
  two of them (id, description); the measured set is 13.
- The classes with the same name do not mean the same thing (ADR-003, ADR-004).

A trial that imported NAMO into the bridge loads (203 classes, 115 enums against 152 and 82 for
the bridge entry alone), and gen-owl then compiles 247 NAMO references in the GitHub form, because
the v1 core's `namo` prefix wins over NAMO's own (ADR-002).

## Decision

1. The bridge and the entry do not import NAMO. NAMO is compiled on its own, from the corrected
   build, and nothing of it enters the NAMHub namespace.
2. A NAMHub record refers to a NAMO class by the class's full IRI under
   `https://w3id.org/monarch-initiative/namo/` and by the pin of the corrected build it was
   checked against (`NAMOPin`: the upstream commit and the sha256 of the corrected `namo.yaml`).
3. The check `tools/namhub_bridge_check.py` refuses an import of NAMO (BR-04), a new class name
   shared with NAMO beyond the five recorded above (BR-04) and any target that is not a class of
   the corrected build (BR-01).

## Consequences

- NAMHub and NAMO each keep their own definitions; the mapping registry says where they meet.
- A NAMO class name cannot be checked by the NAMHub compiler. The registry check (BR-01) does it
  against the corrected build file, and the pin says which build.
- A new NAMO build changes the pin; the registry then has to be re-checked against it.
- The five shared class names stay as they are. They are recorded, not removed; a sixth fails BR-04.

## Evidence

- NAMO classes: 56, enums: 33 (corrected build, SchemaView count).
- Bridge entry compiled alone: 152 classes and 82 enums (the 149 and 79 of the landed v2 entry
  plus 3 classes and 3 enums of the bridge); gen-owl and gen-json-schema succeed; the
  compiled OWL holds 0 references to NAMO.
- Import trial: 203 classes, 115 enums, 248 NAMO references in the OWL of which 247 are in the
  GitHub form and 1 (the NAMO ontology IRI) is in the w3id form.
