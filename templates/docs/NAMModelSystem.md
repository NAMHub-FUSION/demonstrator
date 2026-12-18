# NAMModelSystem

Use for: the biological model behind a NAM (organoid, organ-on-chip, cell line, co-culture or animal model).

Identifier: `NAMhub-NAMModelSystem-0.2.0`

Required: `Component`, `namoModelClass`.

## Fields

| Field | fusionLabel | Type | LinkML v2 or CURATOR IRI | NAMO IRI | Values | List | Alignment |
|---|---|---|---|---|---|---|---|
| `Component` |  | string | none | none | 0 | constant |  |
| `modelSystemName` |  | array of string | none | none | 809 | Sage list |  |
| `namoModelClass` |  | string | https://w3id.org/ndhcc/linkml/namo_model | none | 10 | NAMO classes |  |
| `namStudy` |  | string | https://w3id.org/ndhcc/linkml/configuration_of | none | 0 | free text |  |
| `specimenID` |  | string | none | none | 0 | free text |  |
| `parentSpecimenID` |  | string | none | none | 0 | free text |  |
| `species` |  | string | none | none | 14 | Sage list |  |
| `organ` |  | string | none | none | 28 | Sage list |  |
| `tissue` |  | array of string | none | none | 93 | Sage list |  |
| `sex` |  | string | none | none | 6 | Sage list |  |
| `age` |  | string | none | none | 0 | free text |  |
| `ageUnit` |  | string | none | none | 7 | Sage list |  |
| `diagnosis` |  | string | none | none | 16 | Sage list |  |
| `organModeled` |  | string | none | https://w3id.org/monarch-initiative/namo/organ_modeled | 0 | Fusion list pending |  |
| `cellTypes` |  | string | none | https://w3id.org/monarch-initiative/namo/cell_types | 0 | Fusion list pending |  |
| `cellSource` |  | string | none | https://w3id.org/monarch-initiative/namo/cell_source | 0 | free text |  |
| `cultureConditions` |  | string | none | https://w3id.org/monarch-initiative/namo/culture_conditions | 0 | free text |  |
| `differentiationMethod` |  | string | none | https://w3id.org/monarch-initiative/namo/differentiation_method | 2 | Sage list |  |
| `cultureSystem` |  | string | none | https://w3id.org/monarch-initiative/namo/culture_system | 0 | free text |  |
| `threeDArchitecture` |  | string | none | https://w3id.org/monarch-initiative/namo/three_d_architecture | 6 | NAMO enum |  |
| `microfluidicArchitecture` |  | string | none | https://w3id.org/monarch-initiative/namo/architecture_type | 6 | NAMO enum |  |
| `sensorIntegration` |  | array of string | none | https://w3id.org/monarch-initiative/namo/sensor_integration | 9 | NAMO enum |  |
| `passageRange` |  | string | none | https://w3id.org/monarch-initiative/namo/passage_range | 0 | free text |  |
| `authenticationMethod` |  | string | none | https://w3id.org/monarch-initiative/namo/authentication_method | 0 | free text |  |
| `cocultureConfiguration` |  | string | none | https://w3id.org/monarch-initiative/namo/coculture_configuration | 5 | NAMO enum |  |
| `strain` |  | string | none | https://w3id.org/monarch-initiative/namo/strain | 0 | Fusion list pending |  |
| `lifeStage` |  | string | none | https://w3id.org/monarch-initiative/namo/life_stage | 0 | Fusion list pending |  |

## Counts

27 fields, 1011 values (975 sage, 0 new, 36 namo, 0 curator); Fusion terms 79 exactMatch and 12 closeMatch.

## NAMO conditionals

`namoModelClass` is required. A class-specific field is refused on a record whose class does not carry it:

- `authenticationMethod`: CellLineModel
- `cocultureConfiguration`: CoCulture
- `cultureSystem`: Organoid
- `differentiationMethod`: Organoid
- `lifeStage`: AnimalModel
- `microfluidicArchitecture`: OrganOnChip, TissueOnChip
- `organModeled`: Organoid, OrganOnChip
- `passageRange`: CellLineModel
- `sensorIntegration`: OrganOnChip, TissueOnChip
- `strain`: AnimalModel
- `threeDArchitecture`: Organoid, ThreeDCellCulture

## Example

`examples/NAMModelSystem.example.json` is filled from the landscape row `BWH-Musculoskeletal-001-a`; its provenance is in `examples/NAMModelSystem.example.provenance.json`.

Mapping: `mappings/NAMModelSystem.mapping.jsonld`.
