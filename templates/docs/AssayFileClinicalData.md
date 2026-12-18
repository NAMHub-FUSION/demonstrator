# AssayFileClinicalData

Use for: clinical comparator data.

Identifier: `NAMhub-AssayFileClinicalData-0.2.0`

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

## Counts

17 fields, 1646 values (1646 sage, 0 new, 0 namo, 0 curator); Fusion terms 0 exactMatch and 0 closeMatch.

## Example

`examples/AssayFileClinicalData.example.json` is filled from the landscape row `CCHMC-GIDiseases-ibd-intestinal-biopsies-clin-a`; its provenance is in `examples/AssayFileClinicalData.example.provenance.json`.

Mapping: `mappings/AssayFileClinicalData.mapping.jsonld`.
