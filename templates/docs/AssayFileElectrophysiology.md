# AssayFileElectrophysiology

Use for: multi-electrode array recordings.

Identifier: `NAMhub-AssayFileElectrophysiology-0.2.0`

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
| `recordingTechnique` |  | string | none | none | 0 | Fusion list pending |  |
| `electrodeType` |  | string | none | none | 0 | no list yet, to be minted |  |
| `recordingSource` |  | string | none | none | 5 | Sage list | adopted |
| `experimentalTimepoint` |  | string | none | none | 0 | free text | extended |
| `timepointUnit` |  | string | none | none | 7 | Sage list | extended |

## Counts

22 fields, 1658 values (1658 sage, 0 new, 0 namo, 0 curator); Fusion terms 0 exactMatch and 0 closeMatch.

## Sage alignment

`fusionLabel` is the field's NAMHub name, kept as skos:altLabel in the mapping when the field takes Sage's name.

- `recordingSource`: adopted (test value, values NF 5)
- `experimentalTimepoint`: extended
- `timepointUnit`: extended

## Example

`examples/AssayFileElectrophysiology.example.json` is filled from the landscape row `JHU-OrganoidIntelligence-001`; its provenance is in `examples/AssayFileElectrophysiology.example.provenance.json`.

Mapping: `mappings/AssayFileElectrophysiology.mapping.jsonld`.
