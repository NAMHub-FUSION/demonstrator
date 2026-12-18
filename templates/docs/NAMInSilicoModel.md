# NAMInSilicoModel

Use for: a computational NAM.

Identifier: `NAMhub-NAMInSilicoModel-0.2.0`

Required: `Component`, `namoModelClass`.

## Fields

| Field | fusionLabel | Type | LinkML v2 or CURATOR IRI | NAMO IRI | Values | List | Alignment |
|---|---|---|---|---|---|---|---|
| `Component` |  | string | none | none | 0 | constant |  |
| `resourceType` |  | string | none | none | 13 | Sage list |  |
| `namoModelClass` |  | string | https://w3id.org/ndhcc/linkml/namo_model | none | 6 | NAMO classes |  |
| `namStudy` |  | string | https://w3id.org/ndhcc/linkml/configuration_of | none | 0 | free text |  |
| `toolType` |  | string | none | none | 0 | free text |  |
| `softwareType` |  | string | none | none | 0 | free text |  |
| `programmingLanguage` |  | string | none | none | 9 | Sage list |  |
| `toolLicense` |  | string | none | none | 0 | free text |  |
| `toolVersion` |  | string | none | none | 0 | free text |  |
| `toolDoi` |  | string | none | none | 0 | free text |  |
| `toolHomepage` |  | string | none | none | 0 | free text |  |
| `computationalMethod` |  | string | none | https://w3id.org/monarch-initiative/namo/computational_method | 0 | free text |  |
| `softwarePlatform` |  | string | none | https://w3id.org/monarch-initiative/namo/software_platform | 0 | free text |  |
| `predictionScope` |  | string | none | https://w3id.org/monarch-initiative/namo/prediction_scope | 0 | free text |  |
| `mlAlgorithm` |  | string | none | https://w3id.org/monarch-initiative/namo/ml_algorithm | 10 | NAMO enum |  |
| `featureTypes` |  | array of string | none | https://w3id.org/monarch-initiative/namo/feature_types | 9 | NAMO enum |  |
| `modelInterpretability` |  | string | none | https://w3id.org/monarch-initiative/namo/model_interpretability | 4 | NAMO enum |  |
| `twinScope` |  | string | none | https://w3id.org/monarch-initiative/namo/twin_scope | 5 | NAMO enum |  |
| `activityEndpoint` |  | string | none | https://w3id.org/monarch-initiative/namo/activity_endpoint | 0 | free text |  |
| `compartmentTypes` |  | string | none | https://w3id.org/monarch-initiative/namo/compartment_type | 12 | NAMO enum |  |

## Counts

20 fields, 68 values (22 sage, 0 new, 46 namo, 0 curator); Fusion terms 0 exactMatch and 0 closeMatch.

## NAMO conditionals

`namoModelClass` is required. A class-specific field is refused on a record whose class does not carry it:

- `activityEndpoint`: QSARModel
- `compartmentTypes`: PBPKModel
- `featureTypes`: MLModel
- `mlAlgorithm`: MLModel
- `modelInterpretability`: MLModel
- `twinScope`: DigitalTwin

## Example

`examples/NAMInSilicoModel.example.json` is filled from the landscape row `BWH-Musculoskeletal-008-cell-packing-atlas-insilico-a`; its provenance is in `examples/NAMInSilicoModel.example.provenance.json`.

Mapping: `mappings/NAMInSilicoModel.mapping.jsonld`.
