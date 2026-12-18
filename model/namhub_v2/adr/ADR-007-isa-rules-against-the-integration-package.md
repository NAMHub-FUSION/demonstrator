# ADR-007: The v2.0 ISA rules of this iteration and where they depart from the integration package

Status: accepted for NAMHub LinkML v2.0 (2.0.0-dev). Measured 2026-11-08.

## Context

The integration package (`references/namhub-v2/package/INTEGRATION_SPECIFICATION.md`, section
"Mapping TDC, NAM, Assay, Dataset and files to I-S-A") maps NAMHub objects to ISA as follows:
a TDC is the organization responsible for an Investigation and is not an ISA containment level;
one TDC may support many investigations; a NAM is a linked methodology specification that is not
equivalent to a Study; one ISA grouping is kept per canonical assay initially; one NAM per Study is
not a hard rule.

For this iteration the model owner set four rules for the v2.0 records. They are simpler than the
package in four places, because the landscape records declare one project per TDC, one study per
aim and one declared dataset per row, and they declare no more than that.

## Decision

1. An ISA Investigation equals a TDC in this iteration. The class `NAMHubInvestigation` has
   exactly one record per TDC (`tdc` is required). The TDC stays an Organization record; the two
   are linked one to one and both IRIs are kept.
2. Every NAM is a Study and not every Study is a NAM. `NAMStudy` is a subclass of the v1 `Study`
   that carries the NAM specification (kind, systems, software, context of use, NAMO
   classification). A Study that develops no NAM stays a `Study`.
3. Assays and Datasets are captured from their declarations in the landscape records. In the T3
   form one Assay per DatasetGroup and one Dataset per declared row; in the T1 and T2 forms the v1
   canonical asset key, one Assay per key.
4. A landscape source file is kept as a `LandscapeSourceVersion` with its Synapse provenance. No
   version is deleted or edited; a later version names the one it revises.

The departures from the package are three: rule 1 narrows "many investigations per TDC" to one;
rule 2 makes the NAM a Study where the package keeps it a separate specification; rule 3 takes
the Assay from the declared group where the package keeps one grouping per canonical assay. Rule 4
adds provenance the package does not ask for. The package's Dataset rule is kept: a Dataset is a
companion aggregate and no native ISA Dataset object is created.

## Measured

- `NAMHubInvestigation` is_a `Investigation`; `NAMStudy` is_a `Study`; `NAMHubAssay` is_a `Assay`;
  `NAMHubDataset` is_a `Dataset`; `LandscapeSourceVersion` is_a `LandscapeSourceFile`
  (`specs/namhub_v2/namhub_isa_v2.yaml`: 6 classes including `NAMHubRelease`, 2 enums).
- linkml-validate does not enforce `unique_keys`, so one Investigation per TDC is enforced by the
  check verb (MR-05 (a), `tools/namhub_model_check.py`).
- The package's comment names begin "NDHCC"; the Application Profile V2.0 names begin "NAMHub"
  (`specs/namhub_v2/application_profile/APPLICATION_PROFILE.yaml`, 12 comments).

## Consequences

- A TDC with several projects needs the one-to-one rule relaxed by a later decision; the v1
  Investigation class is unchanged, so that change adds no migration.
- A reader of an exported ISA file sees the NAMStudy as a Study; its NAM specification travels in
  the NAMHub companion record, not in native ISA fields.
- `NAMStudy.continues_iris` keeps every v1 record IRI it continues, so both the v1 NAM IRI and the
  v1 Study IRI resolve to the one record.
