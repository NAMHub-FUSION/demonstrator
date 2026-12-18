# NAMHub v2.0 gap analysis, landscape release of 2026-11-08

## Read this first

Preliminary. These obligations are derived from the plans each TDC submitted in the data landscape survey (release of 2026-11-08), measured against the fields of the NAMHub v2.0 model as it stands today. Descriptors that keep roles apart (for example the species a sample came from versus the species a model represents, or a data type versus a file format) are not yet in the model; when they are, these obligations will be restated against them. Nothing here is a judgement of the TDC: an obligation names information the hub cannot yet record, not a fault in the plan.

It covers 281 current landscape rows from 7 TDCs: 278 placed in a NAM study and 3 not placed until corrected.

## Obligations by TDC

| TDC | missing_field | namo_field_not_stated | model_type_not_stated | correction | unresolved_value | total |
|---|---|---|---|---|---|---|
| BWH-Musculoskeletal | 131 | 584 | 18 | 0 | 19 | 752 |
| CCHMC-GIDiseases | 212 | 569 | 59 | 0 | 123 | 963 |
| JHU-OrganoidIntelligence | 4 | 112 | 0 | 0 | 7 | 123 |
| MIT-WomensHealth | 182 | 984 | 0 | 0 | 27 | 1193 |
| NCATS-FibrosisPathologies | 15 | 77 | 5 | 18 | 0 | 115 |
| Stanford-CardiacOrganoids | 19 | 176 | 1 | 2 | 1 | 199 |
| TAMU-ChemicalToxicology | 16 | 192 | 0 | 0 | 2 | 210 |
| all | 579 | 2694 | 83 | 20 | 179 | 3555 |

What each type means:

- missing_field: A landscape column is empty or holds a placeholder for this row.
- namo_field_not_stated: A field that the NAMO class proposed for this row expects, which the landscape does not state.
- model_type_not_stated: The row names no model type NAMO recognises, or only a general one.
- correction: The row conflicts with the release's identity or date rules and needs the TDC to correct it.
- unresolved_value: A value in a controlled column matches no ontology term.

## Values that match no ontology term

The most used values in controlled columns that resolve to no term. Placeholders such as Unknown are counted as missing fields instead.

| Column | Value | Rows | Why |
|---|---|---|---|
| ApplicableStandards | Data QCd and analyzed according to community standards from Single Cell Best Practices Consortium (PMID: 37002403) | 52 | only a locally minted provisional concept exists; no ontology term |
| DatasetAssay | single-nucleus ATAC-seq | 18 | no entry in the resolution table |
| DatasetAssay | whole exome sequencing | 15 | no entry in the resolution table |
| DatasetCategory | genomic variants | 15 | no entry in the resolution table |
| DatasetFileFormats | Github Repo | 13 | only a locally minted provisional concept exists; no ontology term |
| DatasetFileFormats | h5ad | 13 | no entry in the resolution table |
| DatasetAssay | brightfield microscopy | 12 | no entry in the resolution table |
| DatasetFileFormats | fcs | 9 | only a locally minted provisional concept exists; no ontology term |
| DatasetFileFormats | docker image | 7 | only a locally minted provisional concept exists; no ontology term |
| ApplicableStandards | NWB | 4 | only a locally minted provisional concept exists; no ontology term |
| ApplicableStandards | PCORnet Common Data Model (CDM) | 3 | no entry in the resolution table |
| ApplicableStandards | PSI-compliant formats; HUPO PSI standards | 3 | only a locally minted provisional concept exists; no ontology term |
| DatasetAssay | electron microscopy | 3 | no entry in the resolution table |
| DatasetFileFormats | Dockerimage | 3 | only a locally minted provisional concept exists; no ontology term |
| ApplicableStandards | OME | 2 | only a locally minted provisional concept exists; no ontology term |

Resolution of every distinct value, by column:

| Column | Distinct values | exact | close | model_value | machine_proposed | unresolved |
|---|---|---|---|---|---|---|
| DatasetAssay | 39 | 24 | 8 | 0 | 0 | 7 |
| DatasetSpecies | 3 | 2 | 0 | 0 | 0 | 1 |
| DatasetFileFormats | 32 | 23 | 2 | 0 | 0 | 7 |
| DatasetProcessingLevel | 11 | 0 | 0 | 11 | 0 | 0 |
| DatasetCategory | 29 | 15 | 12 | 0 | 0 | 2 |
| ApplicableStandards | 11 | 0 | 1 | 0 | 0 | 10 |

## What the model cannot yet hold

Every landscape column has a slot in the v2.0 model (0 columns without one). 11 columns have a slot that the v2 records do not yet fill, and 2 are carried as labels not yet resolved to terms.

| Column | Model slot | Status |
|---|---|---|
| ApplicableStandards | NAMHubAssay.applicable_standards | slot_not_populated |
| Comments | NAMHubAssay.comments | slot_not_populated |
| ContextOfUse | NAMHubAssay.context_of_use | slot_not_populated |
| DataContributionLead | NAMHubAssay.contribution_leads | slot_not_populated |
| DatasetAssay | NAMHubAssay.technology_type | carried_unresolved |
| DatasetCategory | NAMHubDataset.dataset_category | slot_not_populated |
| DatasetDescription | NAMHubDataset.description | slot_not_populated |
| DatasetFileFormat | NAMHubDataset.file_formats | slot_not_populated |
| DatasetFileFormats | NAMHubDataset.file_formats | slot_not_populated |
| DatasetSpecies | NAMHubAssay.species | carried_unresolved |
| ExpectedNumberOfFiles | NAMHubDataset.expected_number_of_files | slot_not_populated |
| ExpectedNumberOfSamples | NAMHubDataset.expected_number_of_samples | slot_not_populated |
| UploadByDate | NAMHubDataset.upload_by_date | slot_not_populated |

The NAMO side adds 30 fields that the landscape form has no column for, and ten kinds of mapping gap between ISA, NAMHub and NAMO; UNSUPPORTED_CONCEPTS.json lists each with what would close it.

## How to read each file

- COLLECTION_OBLIGATIONS.json: per TDC, per NAM study, per row, each obligation with its file, row number, landscape id, field, why it matters, and its state (open). Rows not placed are listed under not_placed.
- docs/<TDC>.md: the same obligations for one TDC, as a page to read or send.
- UNRESOLVED_MAPPINGS.json: every distinct value of DatasetAssay, DatasetSpecies, DatasetFileFormat(s), DatasetProcessingLevel, DatasetCategory and ApplicableStandards, the rows using it, how it resolves (exact, close, model_value, machine_proposed or unresolved) and any spelling crosswalk.
- UNSUPPORTED_CONCEPTS.json: the ten kinds of ISA-to-NAMO mapping gap with their sizes, each landscape column against the model, and the NAMO fields the landscape has no column for.
- COUNTS.json: every figure in this summary, and the checks against figures published with the records and the ISA-to-NAMO view.
- INPUTS.json: the sha256 of every file read.
