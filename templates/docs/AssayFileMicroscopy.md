# AssayFileMicroscopy

Use for: confocal, fluorescence, live, brightfield, electron, calcium and second-harmonic imaging, and atomic force microscopy.

Identifier: `NAMhub-AssayFileMicroscopy-0.2.0`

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
| `assay` |  | string | http://purl.obolibrary.org/obo/technology_type | none | 306 | Sage list plus new landscape values |  |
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
| `imagingAssayType` |  | string | none | none | 14 | Sage list |  |
| `objective` |  | string | none | none | 0 | free text |  |
| `microscope` |  | string | none | none | 0 | Fusion list pending |  |
| `channel` |  | string | none | none | 0 | free text |  |
| `nominalMagnification` | `magnification` | string | none | none | 0 | free text | renamed_to_sage |
| `stain` |  | string | none | none | 14 | Fusion list pending; HTAN2 values added | values_added |
| `compoundDose` |  | string | none | none | 0 | free text | adopted |
| `cellType` | `assayCellType` | array of string | none | none | 35 | Sage list | adopted; fusion_name |
| `specimenPreparationMethod` |  | string | none | none | 9 | Sage list | adopted |
| `immersion` |  | string | none | none | 4 | Sage list | adopted |
| `compoundName` | `compound` | string | none | none | 0 | Fusion list pending | extended; renamed_to_sage |
| `compoundDoseUnit` | `concentrationUnit` | string | none | none | 0 | Fusion list pending | extended; renamed_to_sage |

## Counts

29 fields, 1725 values (1722 sage, 3 new, 0 namo, 0 curator); Fusion terms 4 exactMatch and 1 closeMatch.

## Sage alignment

`fusionLabel` is the field's NAMHub name, kept as skos:altLabel in the mapping when the field takes Sage's name.

- `nominalMagnification`: renamed_to_sage (former magnification)
- `stain`: values_added (values 14, source HTAN2 STAINING_METHOD, marked HTAN2)
- `compoundDose`: adopted (test landscape, evidence 105 rows name drugs, doses or treatment)
- `cellType`: adopted (test both, evidence 40 rows, values NF 35, mapped to CL)
- `cellType`: fusion_name
- `specimenPreparationMethod`: adopted (test value, values NF 9)
- `immersion`: adopted (test value, values NF 4)
- `compoundName`: extended
- `compoundName`: renamed_to_sage (former compound)
- `compoundDoseUnit`: extended
- `compoundDoseUnit`: renamed_to_sage (former concentrationUnit)

## Example

`examples/AssayFileMicroscopy.example.json` is filled from the landscape row `BWH-Musculoskeletal-001-a`; its provenance is in `examples/AssayFileMicroscopy.example.provenance.json`.

Mapping: `mappings/AssayFileMicroscopy.mapping.jsonld`.
