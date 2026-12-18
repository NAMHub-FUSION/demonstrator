# AssayFileMassSpectrometry

Use for: mass spectrometry and LC/MS.

Identifier: `NAMhub-AssayFileMassSpectrometry-0.2.0`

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
| `dataCollectionMode` |  | string | none | none | 3 | Sage list |  |
| `isMultiplexed` |  | string | none | none | 0 | no list yet, to be minted |  |
| `detectionMethod` |  | string | none | none | 0 | Fusion list pending |  |
| `compoundDose` |  | string | none | none | 0 | free text | adopted |
| `proteinExtractSource` |  | string | none | none | 4 | Sage list | adopted |
| `compoundName` | `compound` | string | none | none | 0 | Fusion list pending | extended; renamed_to_sage |
| `compoundDoseUnit` | `concentrationUnit` | string | none | none | 0 | Fusion list pending | extended; renamed_to_sage |

## Counts

24 fields, 1653 values (1653 sage, 0 new, 0 namo, 0 curator); Fusion terms 0 exactMatch and 0 closeMatch.

## Sage alignment

`fusionLabel` is the field's NAMHub name, kept as skos:altLabel in the mapping when the field takes Sage's name.

- `compoundDose`: adopted (test landscape, evidence 105 rows name drugs, doses or treatment)
- `proteinExtractSource`: adopted (test value, values NF 4)
- `compoundName`: extended
- `compoundName`: renamed_to_sage (former compound)
- `compoundDoseUnit`: extended
- `compoundDoseUnit`: renamed_to_sage (former concentrationUnit)

## Example

`examples/AssayFileMassSpectrometry.example.json` is filled from the landscape row `BWH-Musculoskeletal-010-articular-cartilage-organoids-ms-a`; its provenance is in `examples/AssayFileMassSpectrometry.example.provenance.json`.

Mapping: `mappings/AssayFileMassSpectrometry.mapping.jsonld`.
