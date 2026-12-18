# ADR-009: What linkml-validate does not enforce, and the check verb that does

Status: accepted for NAMHub LinkML v2.0 (2.0.0-dev). Measured 2026-11-08.

## Context

The v2.0 schema states two kinds of rule that linkml-validate (linkml 1.9.4) does not enforce when it
validates a document:

- `unique_keys` on a class (one Investigation per TDC).
- A class-level `any_of` (exactly one of `namo_binding` and `other_class` on a classification).

A document that breaks either rule validates clean. Relying on the schema text alone would give a
rule that reads as enforced and is not.

## Decision

1. The rules the validator does not enforce are enforced by `tools/namhub_model_check.py
   check-release`, which runs MR-04 (the file validates under linkml-validate against the entry)
   and then MR-05 on a file that passes MR-04:
   (a) two Investigations name one TDC; (b) a classification has neither `namo_binding` nor
   `other_class`; (c) it has both; (d) a NAMStudy's `continues_iris` holds its own id; (e) an IRI
   in `continues_iris` is held or used as an id by another record; (f) a declared_only
   realization carries a material.
2. The rules the validator does enforce stay in the schema (required slots, enums, patterns and the
   `rules` blocks for evidenced realizations and software components) and are tested with a
   fixture each.
3. The schema text names the check verb where it relies on it (the `one_per_tdc` and
   `one_class_required` annotations).

## Measured

- A release with two Investigations of one TDC validates clean; MR-05 (a) refuses it.
- A classification with neither or both of the two slots validates clean; MR-05 (b) and (c) refuse
  it.
- The validator refuses, each with its own message: a NAMO CURIE in place of a full IRI, a
  `nam_spec_kind` outside NAMKindEnum, an Investigation without `tdc`, an evidenced realization
  without a material, a software component with a system, a software component without software, a
  binding role outside the eight, a malformed version sha256.

## Consequences

- A producer of v2.0 records runs `check-release` as well as linkml-validate before a release.
- A new validator version that enforces these rules would make the MR-05 clauses redundant; they
  stay until a decision removes them.
- MR-05 reads the document, not the store: it cannot see a record that lives outside the file.
