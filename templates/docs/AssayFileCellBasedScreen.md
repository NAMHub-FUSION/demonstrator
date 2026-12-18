# AssayFileCellBasedScreen

Use for: viability assays, compound screens, ELISA and high-content screening.

Identifier: `NAMhub-AssayFileCellBasedScreen-0.2.0`

Required: `Component`.

## Fields

| Field | fusionLabel | Type | LinkML v2 or CURATOR IRI | NAMO IRI | Values | List | Alignment |
|---|---|---|---|---|---|---|---|
| `Component` |  | string | none | none | 0 | constant |  |
| `resourceType` |  | string | none | none | 13 | Sage list |  |
| `landscapeId` |  | string | https://w3id.org/ndhcc/linkml/landscape_id | none | 0 | free text |  |
| `datasetGroup` |  | string | https://w3id.org/ndhcc/linkml/dataset_group | none | 0 | free text |  |
| `derivedFrom` |  | string | https://w3id.org/ndhcc/linkml/derived_from_assay | none | 0 | free text |  |
| `namStudy` |  | string | https://w3id.org/ndhcc/linkml/study | none | 0 | free text |  |
| `assay` |  | string | http://purl.obolibrary.org/obo/technology_type | none | 303 | Sage list |  |
| `dataType` |  | string | https://w3id.org/ndhcc/linkml/dataset_category | none | 58 | Sage list |  |
| `dataSubtype` |  | string | none | none | 6 | Sage list |  |
| `fileFormat` |  | string | https://w3id.org/ndhcc/linkml/file_formats | none | 213 | Sage list |  |
| `processingLevel` |  | string | https://w3id.org/ndhcc/linkml/processing_level | none | 7 | Sage list |  |
| `species` |  | string | http://purl.obolibrary.org/obo/species | none | 14 | Sage list |  |
| `modelSystemName` |  | array of string | none | none | 809 | Sage list |  |
| `specimenID` |  | string | none | none | 0 | free text |  |
| `parentSpecimenID` |  | string | none | none | 0 | free text |  |
| `platform` |  | string | none | none | 223 | Sage list |  |
| `comments` |  | string | none | none | 0 | free text |  |
| `experimentalTimepoint` |  | string | none | none | 0 | free text |  |
| `timepointUnit` |  | string | none | none | 7 | Sage list |  |
| `readout` |  | string | none | none | 0 | Fusion list pending |  |
| `compoundName` | `compound` | string | none | none | 0 | Fusion list pending | renamed_to_sage |
| `compoundDoseUnit` | `concentrationUnit` | string | none | none | 0 | Fusion list pending | renamed_to_sage |
| `plateFormat` |  | string | none | none | 0 | no list yet, to be minted |  |
| `reporterGene` | `reporter` | string | none | none | 0 | no list yet, to be minted | renamed_to_sage |
| `compoundDose` |  | string | none | none | 0 | free text | adopted |
| `cellType` | `assayCellType` | array of string | none | none | 35 | Sage list | adopted; fusion_name |

## Counts

26 fields, 1688 values (1688 sage, 0 new, 0 namo, 0 curator); Fusion terms 4 exactMatch and 1 closeMatch.

## Sage alignment

`fusionLabel` is the field's NAMHub name, kept as skos:altLabel in the mapping when the field takes Sage's name.

- `compoundName`: renamed_to_sage (former compound)
- `compoundDoseUnit`: renamed_to_sage (former concentrationUnit)
- `reporterGene`: renamed_to_sage (former reporter)
- `compoundDose`: adopted (test landscape, evidence 105 rows name drugs, doses or treatment)
- `cellType`: adopted (test both, evidence 40 rows, values NF 35, mapped to CL)
- `cellType`: fusion_name

## Example

`examples/AssayFileCellBasedScreen.example.json` is filled from the landscape row `BWH-Musculoskeletal-007-articular-cartilage-organoids-viab-a`; its provenance is in `examples/AssayFileCellBasedScreen.example.provenance.json`.

Mapping: `mappings/AssayFileCellBasedScreen.mapping.jsonld`.
