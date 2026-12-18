# The ISA-to-NAMO view of the landscape records (release 2026-11-08)

PRELIMINARY: every mapping here is machine-proposed by a versioned rule table and provisional until a curator reviews it.

## What the files hold

- ISA_NAMO_VIEW.json: one entry per current landscape row: its ISA placement and its proposed NAMO class with the exact text.
- NAMO_CLASSIFICATIONS.yaml: per NAMStudy, the NAMO classes proposed for its rows.
- MAPPING_GAPS.json and INFORMATION_GAPS.json: the two gap reports.

## Counts

281 rows, 278 admitted, 216 proposals, 62 with no NAMO cue, 21 reaching only an abstract NAMO branch.

## Mapping gaps

- a_isa_without_namo: 3
- b_namhub_without_namo: 2
- c_namo_study_dataset_vs_isa: 2
- d_biolink_standins: 6
- e_unused_obi_enums: 3
- f_namo_unversioned: 1
- g_closure_roots_unenforced: 1
- h_abstract_branch_only: 21
- i_no_namo_cue: 12
- j_unregistered_prefix: 3

## Information gaps

- CellularSystem: 8 expected NAMO slots not declared
- CoCulture: 11 expected NAMO slots not declared
- InSilicoModel: 9 expected NAMO slots not declared
- MLModel: 14 expected NAMO slots not declared
- OrganOnChip: 12 expected NAMO slots not declared
- Organoid: 14 expected NAMO slots not declared
- ThreeDCellCulture: 11 expected NAMO slots not declared

## Reviewing a proposal

Each entry carries its rule id and the matched text; a curator accepts or corrects the class, and the review state changes from machine_parsed.
