# AssayFileSingleNucleusATACSeq

Use for: single-nucleus and single-cell ATAC-seq.

Identifier: `NAMhub-AssayFileSingleNucleusATACSeq-0.2.0`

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
| `assay` |  | string | http://purl.obolibrary.org/obo/technology_type | none | 304 | Sage list plus new landscape values |  |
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
| `libraryPrepMethod` | `libraryPreparationMethod` | string | none | none | 61 | Sage list with ARK values merged | renamed_to_sage |
| `runType` |  | string | none | none | 2 | Sage list |  |
| `nucleicAcidSource` |  | string | none | none | 12 | Sage list |  |
| `singleCellIsolationMethod` |  | string | none | none | 6 | Sage list |  |
| `dissociationMethod` |  | string | none | none | 4 | Sage list |  |
| `readLength` |  | string | none | none | 0 | free text |  |
| `libraryStrand` |  | string | none | none | 0 | no list yet, to be minted |  |
| `alignmentReference` | `referenceGenome` | array of string | none | none | 14 | Sage list | renamed_to_sage |
| `compoundDose` |  | string | none | none | 0 | free text | adopted |
| `cellType` | `assayCellType` | array of string | none | none | 35 | Sage list | adopted; fusion_name |
| `genePerturbationTechnology` |  | string | none | none | 4 | Sage list | adopted |
| `genePerturbationType` |  | string | none | none | 4 | Sage list | adopted |
| `genePerturbed` |  | string | none | none | 0 | free text | adopted |
| `specimenPreparationMethod` |  | string | none | none | 9 | Sage list | adopted |
| `libraryPrep` |  | string | none | none | 6 | Sage list | adopted |
| `compoundName` | `compound` | string | none | none | 0 | Fusion list pending | extended; renamed_to_sage |
| `compoundDoseUnit` | `concentrationUnit` | string | none | none | 0 | Fusion list pending | extended; renamed_to_sage |

## Counts

34 fields, 1804 values (1803 sage, 1 new, 0 namo, 0 curator); Fusion terms 4 exactMatch and 1 closeMatch.

## Sage alignment

`fusionLabel` is the field's NAMHub name, kept as skos:altLabel in the mapping when the field takes Sage's name.

- `libraryPrepMethod`: renamed_to_sage (former libraryPreparationMethod, values ARK 41 merged into libraryPreparationMethod, marked ARK)
- `alignmentReference`: renamed_to_sage (former referenceGenome, values ARK 14 added, marked ARK)
- `compoundDose`: adopted (test landscape, evidence 105 rows name drugs, doses or treatment)
- `cellType`: adopted (test both, evidence 40 rows, values NF 35, mapped to CL)
- `cellType`: fusion_name
- `genePerturbationTechnology`: adopted (test landscape, evidence 16 rows, values NF 4)
- `genePerturbationType`: adopted (test landscape, evidence 16 rows, values NF 4)
- `genePerturbed`: adopted (test landscape, evidence 16 rows)
- `specimenPreparationMethod`: adopted (test value, values NF 9)
- `libraryPrep`: adopted (test value, values NF 6: the library selection method, distinct from the kit)
- `compoundName`: extended
- `compoundName`: renamed_to_sage (former compound)
- `compoundDoseUnit`: extended
- `compoundDoseUnit`: renamed_to_sage (former concentrationUnit)

## Example

`examples/AssayFileSingleNucleusATACSeq.example.json` is filled from the landscape row `CCHMC-GIDiseases-001-snatac-a`; its provenance is in `examples/AssayFileSingleNucleusATACSeq.example.provenance.json`.

Mapping: `mappings/AssayFileSingleNucleusATACSeq.mapping.jsonld`.
