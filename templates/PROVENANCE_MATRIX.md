# Provenance matrix, release 0.2.0

Projection of NAMHub LinkML v2.0 into 16 Synapse-registrable JSON schemas under the organization NAMhub, and 7 mappings onto Sage's nam-hub-models classes. Every number below is a count of the mapping files in this release; the check re-derives them.

## Fields and values per template

| Template | Layer | Fields | LinkML IRI | NAMO IRI | Sage source | Values | sage | new | namo | curator | Fusion exact | Fusion close |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PortalStudies | catalogue | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PortalNAMs | catalogue | 21 | 21 | 0 | 0 | 36 | 0 | 0 | 16 | 20 | 0 | 0 |
| PortalDatasets | catalogue | 19 | 19 | 0 | 0 | 415 | 0 | 0 | 0 | 415 | 0 | 0 |
| PortalPeople | catalogue | 11 | 11 | 0 | 0 | 6 | 0 | 0 | 0 | 6 | 0 | 0 |
| PortalGrants | catalogue | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PortalPublications | catalogue | 14 | 14 | 0 | 0 | 266 | 0 | 0 | 0 | 266 | 0 | 0 |
| PortalLandscape | catalogue | 20 | 20 | 0 | 0 | 417 | 0 | 0 | 0 | 417 | 0 | 0 |
| NAMModelSystem | entity | 27 | 2 | 14 | 11 | 1011 | 975 | 0 | 36 | 0 | 79 | 12 |
| NAMInSilicoModel | resource | 20 | 2 | 9 | 8 | 68 | 22 | 0 | 46 | 0 | 0 | 0 |
| AssayFileRNASeq | file | 34 | 9 | 0 | 28 | 1780 | 1780 | 0 | 0 | 0 | 4 | 1 |
| AssayFileSingleCellRNASeq | file | 34 | 9 | 0 | 28 | 1780 | 1780 | 0 | 0 | 0 | 4 | 1 |
| AssayFileSingleNucleusRNASeq | file | 34 | 9 | 0 | 28 | 1803 | 1803 | 0 | 0 | 0 | 4 | 1 |
| AssayFileSingleNucleusATACSeq | file | 34 | 9 | 0 | 28 | 1804 | 1803 | 1 | 0 | 0 | 4 | 1 |
| AssayFileSpatialTranscriptomics | file | 34 | 9 | 0 | 28 | 1780 | 1780 | 0 | 0 | 0 | 4 | 1 |
| AssayFileOtherSequencing | file | 34 | 9 | 0 | 28 | 1762 | 1762 | 0 | 0 | 0 | 4 | 1 |
| AssayFileMicroscopy | file | 29 | 9 | 0 | 21 | 1725 | 1722 | 3 | 0 | 0 | 4 | 1 |
| AssayFileImmunoMicroscopy | file | 29 | 9 | 0 | 21 | 1723 | 1722 | 1 | 0 | 0 | 4 | 1 |
| AssayFileDigitalPathology | file | 29 | 9 | 0 | 21 | 1722 | 1722 | 0 | 0 | 0 | 4 | 1 |
| AssayFileMassSpectrometry | file | 24 | 9 | 0 | 17 | 1653 | 1653 | 0 | 0 | 0 | 0 | 0 |
| AssayFileFlowCytometry | file | 26 | 9 | 0 | 19 | 1688 | 1688 | 0 | 0 | 0 | 4 | 1 |
| AssayFileElectrophysiology | file | 22 | 9 | 0 | 15 | 1658 | 1658 | 0 | 0 | 0 | 0 | 0 |
| AssayFileCellBasedScreen | file | 26 | 9 | 0 | 19 | 1688 | 1688 | 0 | 0 | 0 | 4 | 1 |
| AssayFileClinicalData | file | 17 | 9 | 0 | 12 | 1646 | 1646 | 0 | 0 | 0 | 0 | 0 |
| total | | 559 | 236 | 23 | 332 | 26431 | 25204 | 5 | 98 | 1124 | 123 | 23 |

Value sources: `sage` is a label of a pinned Sage schema or a mirrored Sage template, exact, marked with its DCC (NF, ARK, HTAN2, AD, ELITE, MC2); `new` is a value the landscape declares that no Sage list holds; `namo` is a NAMO class or enum member; `curator` is a member of a CURATOR enum. Fusion terms are the committed SSSOM bindings (exactMatch or closeMatch, kept as such), all provisional.

## The plan

The plan holds 16 templates and 453 fields; unresolved references: 0.

## Sage keyword set

Computed from the 50 pinned Sage schemas: 19 keywords ($id, $schema, additionalProperties, allOf, anyOf, const, description, enum, format, if, items, maximum, minimum, not, pattern, required, then, title, type). It is a subset of the Synapse list pinned as read on 2026-11-09 (32 keywords; not verified by this release).

## Fusion bindings

The SSSOM file holds 8528 value-set members in 41 Sage value sets (2335 exactMatch, 300 closeMatch, 5893 no term found). 37 of the sets are reached from the pinned Sage lists by the set id (sha1 of the sorted list); 4 are not.

## Landscape values against the Sage lists

| Field | Column | Declared | In a Sage list | In none | Carried as new | In no template |
|---|---|---|---|---|---|---|
| assay | DatasetAssay | 31 | 26 | 5 | 4 | 1 |
| dataType | DatasetCategory | 21 | 19 | 2 | 0 | 2 |
| fileFormat | DatasetFileFormat | 25 | 23 | 2 | 1 | 1 |
| processingLevel | DatasetProcessingLevel | 7 | 7 | 0 | 0 | 0 |
| species | DatasetSpecies | 2 | 1 | 1 | 0 | 1 |

## Mirrors of Sage templates

Each mirror template follows the Sage template Sage's namhub-dcc mapping chose for its assays. Shared fields are counted by exact name against the mirrored template's properties (with those its allOf branches add); coverage is the share of the Sage template's fields the mirror carries.

| Template | DCC | Sage template | Commit | Sage fields | Our fields | Shared (exact) | Coverage of Sage | Shared (letters and digits) |
|---|---|---|---|---|---|---|---|---|
| AssayFileRNASeq | NF | RNASeqTemplate | 1f42548 | 41 | 34 | 21 | 51.2% | 21 |
| AssayFileSingleCellRNASeq | NF | ScRNASeqTemplate | 1f42548 | 43 | 34 | 22 | 51.2% | 22 |
| AssayFileSingleNucleusRNASeq | ARK | SnRNASeqAssayMetadataTemplate | 2865a84 | 17 | 34 | 5 | 29.4% | 5 |
| AssayFileSingleNucleusATACSeq | ARK | SnATACseqAssayMetadataTemplate | 2865a84 | 17 | 34 | 5 | 29.4% | 5 |
| AssayFileSpatialTranscriptomics | NF | SpatialTranscriptomicsSequencingTemplate | 1f42548 | 31 | 34 | 14 | 45.2% | 14 |
| AssayFileMicroscopy | NF | MicroscopyAssayTemplate | 1f42548 | 30 | 29 | 13 | 43.3% | 13 |
| AssayFileImmunoMicroscopy | NF | ImmunoMicroscopyTemplate | 1f42548 | 35 | 29 | 14 | 40.0% | 14 |
| AssayFileDigitalPathology | HTAN2 | HTAN.DigitalPathologyData | v1.5.0 | 28 | 29 | 5 | 17.9% | 5 |
| AssayFileMassSpectrometry | NF | MassSpecAssayTemplate | 1f42548 | 24 | 24 | 12 | 50.0% | 12 |
| AssayFileFlowCytometry | NF | FlowCytometryTemplate | 1f42548 | 21 | 26 | 9 | 42.9% | 9 |
| AssayFileElectrophysiology | NF | ElectrophysiologyAssayTemplate | 1f42548 | 26 | 22 | 11 | 42.3% | 11 |
| AssayFileClinicalData | NF | ClinicalAssayTemplate | 1f42548 | 25 | 17 | 7 | 28.0% | 7 |

## Sage alignment

Fields renamed to Sage's name (the former NAMHub name kept as `fusionLabel`, skos:altLabel in the mapping), adopted from Sage, extended to more templates, or given added values, with the test and evidence the ruling states.

| Template | Field | fusionLabel | Rule | Test | Evidence | Values |
|---|---|---|---|---|---|---|
| AssayFileRNASeq | libraryPreparationMethod |  | values_added |  |  | NF 25 merged, marked NF |
| AssayFileRNASeq | alignmentReference | referenceGenome | renamed_to_sage |  |  | ARK 14 added, marked ARK |
| AssayFileRNASeq | compoundDose |  | adopted | landscape | 105 rows name drugs, doses or treatment |  |
| AssayFileRNASeq | cellType | assayCellType | adopted | both | 40 rows | NF 35, mapped to CL |
| AssayFileRNASeq | cellType | assayCellType | fusion_name |  |  |  |
| AssayFileRNASeq | genePerturbationTechnology |  | adopted | landscape | 16 rows | NF 4 |
| AssayFileRNASeq | genePerturbationType |  | adopted | landscape | 16 rows | NF 4 |
| AssayFileRNASeq | genePerturbed |  | adopted | landscape | 16 rows |  |
| AssayFileRNASeq | specimenPreparationMethod |  | adopted | value |  | NF 9 |
| AssayFileRNASeq | libraryPrep |  | adopted | value |  | NF 6: the library selection method, distinct from the kit |
| AssayFileRNASeq | compoundName | compound | extended |  |  |  |
| AssayFileRNASeq | compoundName | compound | renamed_to_sage |  |  |  |
| AssayFileRNASeq | compoundDoseUnit | concentrationUnit | extended |  |  |  |
| AssayFileRNASeq | compoundDoseUnit | concentrationUnit | renamed_to_sage |  |  |  |
| AssayFileSingleCellRNASeq | libraryPreparationMethod |  | values_added |  |  | NF 25 merged, marked NF |
| AssayFileSingleCellRNASeq | alignmentReference | referenceGenome | renamed_to_sage |  |  | ARK 14 added, marked ARK |
| AssayFileSingleCellRNASeq | compoundDose |  | adopted | landscape | 105 rows name drugs, doses or treatment |  |
| AssayFileSingleCellRNASeq | cellType | assayCellType | adopted | both | 40 rows | NF 35, mapped to CL |
| AssayFileSingleCellRNASeq | cellType | assayCellType | fusion_name |  |  |  |
| AssayFileSingleCellRNASeq | genePerturbationTechnology |  | adopted | landscape | 16 rows | NF 4 |
| AssayFileSingleCellRNASeq | genePerturbationType |  | adopted | landscape | 16 rows | NF 4 |
| AssayFileSingleCellRNASeq | genePerturbed |  | adopted | landscape | 16 rows |  |
| AssayFileSingleCellRNASeq | specimenPreparationMethod |  | adopted | value |  | NF 9 |
| AssayFileSingleCellRNASeq | libraryPrep |  | adopted | value |  | NF 6: the library selection method, distinct from the kit |
| AssayFileSingleCellRNASeq | compoundName | compound | extended |  |  |  |
| AssayFileSingleCellRNASeq | compoundName | compound | renamed_to_sage |  |  |  |
| AssayFileSingleCellRNASeq | compoundDoseUnit | concentrationUnit | extended |  |  |  |
| AssayFileSingleCellRNASeq | compoundDoseUnit | concentrationUnit | renamed_to_sage |  |  |  |
| AssayFileSingleNucleusRNASeq | libraryPrepMethod | libraryPreparationMethod | renamed_to_sage |  |  | ARK 41 merged into libraryPreparationMethod, marked ARK |
| AssayFileSingleNucleusRNASeq | alignmentReference | referenceGenome | renamed_to_sage |  |  | ARK 14 added, marked ARK |
| AssayFileSingleNucleusRNASeq | compoundDose |  | adopted | landscape | 105 rows name drugs, doses or treatment |  |
| AssayFileSingleNucleusRNASeq | cellType | assayCellType | adopted | both | 40 rows | NF 35, mapped to CL |
| AssayFileSingleNucleusRNASeq | cellType | assayCellType | fusion_name |  |  |  |
| AssayFileSingleNucleusRNASeq | genePerturbationTechnology |  | adopted | landscape | 16 rows | NF 4 |
| AssayFileSingleNucleusRNASeq | genePerturbationType |  | adopted | landscape | 16 rows | NF 4 |
| AssayFileSingleNucleusRNASeq | genePerturbed |  | adopted | landscape | 16 rows |  |
| AssayFileSingleNucleusRNASeq | specimenPreparationMethod |  | adopted | value |  | NF 9 |
| AssayFileSingleNucleusRNASeq | libraryPrep |  | adopted | value |  | NF 6: the library selection method, distinct from the kit |
| AssayFileSingleNucleusRNASeq | compoundName | compound | extended |  |  |  |
| AssayFileSingleNucleusRNASeq | compoundName | compound | renamed_to_sage |  |  |  |
| AssayFileSingleNucleusRNASeq | compoundDoseUnit | concentrationUnit | extended |  |  |  |
| AssayFileSingleNucleusRNASeq | compoundDoseUnit | concentrationUnit | renamed_to_sage |  |  |  |
| AssayFileSingleNucleusATACSeq | libraryPrepMethod | libraryPreparationMethod | renamed_to_sage |  |  | ARK 41 merged into libraryPreparationMethod, marked ARK |
| AssayFileSingleNucleusATACSeq | alignmentReference | referenceGenome | renamed_to_sage |  |  | ARK 14 added, marked ARK |
| AssayFileSingleNucleusATACSeq | compoundDose |  | adopted | landscape | 105 rows name drugs, doses or treatment |  |
| AssayFileSingleNucleusATACSeq | cellType | assayCellType | adopted | both | 40 rows | NF 35, mapped to CL |
| AssayFileSingleNucleusATACSeq | cellType | assayCellType | fusion_name |  |  |  |
| AssayFileSingleNucleusATACSeq | genePerturbationTechnology |  | adopted | landscape | 16 rows | NF 4 |
| AssayFileSingleNucleusATACSeq | genePerturbationType |  | adopted | landscape | 16 rows | NF 4 |
| AssayFileSingleNucleusATACSeq | genePerturbed |  | adopted | landscape | 16 rows |  |
| AssayFileSingleNucleusATACSeq | specimenPreparationMethod |  | adopted | value |  | NF 9 |
| AssayFileSingleNucleusATACSeq | libraryPrep |  | adopted | value |  | NF 6: the library selection method, distinct from the kit |
| AssayFileSingleNucleusATACSeq | compoundName | compound | extended |  |  |  |
| AssayFileSingleNucleusATACSeq | compoundName | compound | renamed_to_sage |  |  |  |
| AssayFileSingleNucleusATACSeq | compoundDoseUnit | concentrationUnit | extended |  |  |  |
| AssayFileSingleNucleusATACSeq | compoundDoseUnit | concentrationUnit | renamed_to_sage |  |  |  |
| AssayFileSpatialTranscriptomics | libraryPreparationMethod |  | values_added |  |  | NF 25 merged, marked NF |
| AssayFileSpatialTranscriptomics | alignmentReference | referenceGenome | renamed_to_sage |  |  | ARK 14 added, marked ARK |
| AssayFileSpatialTranscriptomics | compoundDose |  | adopted | landscape | 105 rows name drugs, doses or treatment |  |
| AssayFileSpatialTranscriptomics | cellType | assayCellType | adopted | both | 40 rows | NF 35, mapped to CL |
| AssayFileSpatialTranscriptomics | cellType | assayCellType | fusion_name |  |  |  |
| AssayFileSpatialTranscriptomics | genePerturbationTechnology |  | adopted | landscape | 16 rows | NF 4 |
| AssayFileSpatialTranscriptomics | genePerturbationType |  | adopted | landscape | 16 rows | NF 4 |
| AssayFileSpatialTranscriptomics | genePerturbed |  | adopted | landscape | 16 rows |  |
| AssayFileSpatialTranscriptomics | specimenPreparationMethod |  | adopted | value |  | NF 9 |
| AssayFileSpatialTranscriptomics | libraryPrep |  | adopted | value |  | NF 6: the library selection method, distinct from the kit |
| AssayFileSpatialTranscriptomics | compoundName | compound | extended |  |  |  |
| AssayFileSpatialTranscriptomics | compoundName | compound | renamed_to_sage |  |  |  |
| AssayFileSpatialTranscriptomics | compoundDoseUnit | concentrationUnit | extended |  |  |  |
| AssayFileSpatialTranscriptomics | compoundDoseUnit | concentrationUnit | renamed_to_sage |  |  |  |
| AssayFileOtherSequencing | alignmentReference | referenceGenome | renamed_to_sage |  |  | ARK 14 added, marked ARK |
| AssayFileOtherSequencing | compoundDose |  | adopted | landscape | 105 rows name drugs, doses or treatment |  |
| AssayFileOtherSequencing | cellType | assayCellType | adopted | both | 40 rows | NF 35, mapped to CL |
| AssayFileOtherSequencing | cellType | assayCellType | fusion_name |  |  |  |
| AssayFileOtherSequencing | genePerturbationTechnology |  | adopted | landscape | 16 rows | NF 4 |
| AssayFileOtherSequencing | genePerturbationType |  | adopted | landscape | 16 rows | NF 4 |
| AssayFileOtherSequencing | genePerturbed |  | adopted | landscape | 16 rows |  |
| AssayFileOtherSequencing | specimenPreparationMethod |  | adopted | value |  | NF 9 |
| AssayFileOtherSequencing | libraryPrep |  | adopted | value |  | NF 6: the library selection method, distinct from the kit |
| AssayFileOtherSequencing | compoundName | compound | extended |  |  |  |
| AssayFileOtherSequencing | compoundName | compound | renamed_to_sage |  |  |  |
| AssayFileOtherSequencing | compoundDoseUnit | concentrationUnit | extended |  |  |  |
| AssayFileOtherSequencing | compoundDoseUnit | concentrationUnit | renamed_to_sage |  |  |  |
| AssayFileMicroscopy | nominalMagnification | magnification | renamed_to_sage |  |  |  |
| AssayFileMicroscopy | stain |  | values_added |  |  | 14 |
| AssayFileMicroscopy | compoundDose |  | adopted | landscape | 105 rows name drugs, doses or treatment |  |
| AssayFileMicroscopy | cellType | assayCellType | adopted | both | 40 rows | NF 35, mapped to CL |
| AssayFileMicroscopy | cellType | assayCellType | fusion_name |  |  |  |
| AssayFileMicroscopy | specimenPreparationMethod |  | adopted | value |  | NF 9 |
| AssayFileMicroscopy | immersion |  | adopted | value |  | NF 4 |
| AssayFileMicroscopy | compoundName | compound | extended |  |  |  |
| AssayFileMicroscopy | compoundName | compound | renamed_to_sage |  |  |  |
| AssayFileMicroscopy | compoundDoseUnit | concentrationUnit | extended |  |  |  |
| AssayFileMicroscopy | compoundDoseUnit | concentrationUnit | renamed_to_sage |  |  |  |
| AssayFileImmunoMicroscopy | nominalMagnification | magnification | renamed_to_sage |  |  |  |
| AssayFileImmunoMicroscopy | stain |  | values_added |  |  | 14 |
| AssayFileImmunoMicroscopy | compoundDose |  | adopted | landscape | 105 rows name drugs, doses or treatment |  |
| AssayFileImmunoMicroscopy | cellType | assayCellType | adopted | both | 40 rows | NF 35, mapped to CL |
| AssayFileImmunoMicroscopy | cellType | assayCellType | fusion_name |  |  |  |
| AssayFileImmunoMicroscopy | specimenPreparationMethod |  | adopted | value |  | NF 9 |
| AssayFileImmunoMicroscopy | immersion |  | adopted | value |  | NF 4 |
| AssayFileImmunoMicroscopy | compoundName | compound | extended |  |  |  |
| AssayFileImmunoMicroscopy | compoundName | compound | renamed_to_sage |  |  |  |
| AssayFileImmunoMicroscopy | compoundDoseUnit | concentrationUnit | extended |  |  |  |
| AssayFileImmunoMicroscopy | compoundDoseUnit | concentrationUnit | renamed_to_sage |  |  |  |
| AssayFileDigitalPathology | FILE_FORMAT | fileFormat | mirror_name |  |  |  |
| AssayFileDigitalPathology | SPECIES | species | mirror_name |  |  |  |
| AssayFileDigitalPathology | OBJECTIVE | objective | mirror_name |  |  |  |
| AssayFileDigitalPathology | NOMINAL_MAGNIFICATION | magnification | renamed_to_sage |  |  |  |
| AssayFileDigitalPathology | NOMINAL_MAGNIFICATION | magnification | mirror_name |  |  |  |
| AssayFileDigitalPathology | stain |  | values_added |  |  | 14 |
| AssayFileDigitalPathology | compoundDose |  | adopted | landscape | 105 rows name drugs, doses or treatment |  |
| AssayFileDigitalPathology | cellType | assayCellType | adopted | both | 40 rows | NF 35, mapped to CL |
| AssayFileDigitalPathology | cellType | assayCellType | fusion_name |  |  |  |
| AssayFileDigitalPathology | specimenPreparationMethod |  | adopted | value |  | NF 9 |
| AssayFileDigitalPathology | IMMERSION | immersion | adopted | value |  | NF 4 |
| AssayFileDigitalPathology | IMMERSION | immersion | mirror_name |  |  |  |
| AssayFileDigitalPathology | compoundName | compound | extended |  |  |  |
| AssayFileDigitalPathology | compoundName | compound | renamed_to_sage |  |  |  |
| AssayFileDigitalPathology | compoundDoseUnit | concentrationUnit | extended |  |  |  |
| AssayFileDigitalPathology | compoundDoseUnit | concentrationUnit | renamed_to_sage |  |  |  |
| AssayFileMassSpectrometry | compoundDose |  | adopted | landscape | 105 rows name drugs, doses or treatment |  |
| AssayFileMassSpectrometry | proteinExtractSource |  | adopted | value |  | NF 4 |
| AssayFileMassSpectrometry | compoundName | compound | extended |  |  |  |
| AssayFileMassSpectrometry | compoundName | compound | renamed_to_sage |  |  |  |
| AssayFileMassSpectrometry | compoundDoseUnit | concentrationUnit | extended |  |  |  |
| AssayFileMassSpectrometry | compoundDoseUnit | concentrationUnit | renamed_to_sage |  |  |  |
| AssayFileFlowCytometry | compoundName | compound | renamed_to_sage |  |  |  |
| AssayFileFlowCytometry | compoundDoseUnit | concentrationUnit | renamed_to_sage |  |  |  |
| AssayFileFlowCytometry | reporterGene | reporter | renamed_to_sage |  |  |  |
| AssayFileFlowCytometry | compoundDose |  | adopted | landscape | 105 rows name drugs, doses or treatment |  |
| AssayFileFlowCytometry | cellType | assayCellType | adopted | both | 40 rows | NF 35, mapped to CL |
| AssayFileFlowCytometry | cellType | assayCellType | fusion_name |  |  |  |
| AssayFileElectrophysiology | recordingSource |  | adopted | value |  | NF 5 |
| AssayFileElectrophysiology | experimentalTimepoint |  | extended |  |  |  |
| AssayFileElectrophysiology | timepointUnit |  | extended |  |  |  |
| AssayFileCellBasedScreen | compoundName | compound | renamed_to_sage |  |  |  |
| AssayFileCellBasedScreen | compoundDoseUnit | concentrationUnit | renamed_to_sage |  |  |  |
| AssayFileCellBasedScreen | reporterGene | reporter | renamed_to_sage |  |  |  |
| AssayFileCellBasedScreen | compoundDose |  | adopted | landscape | 105 rows name drugs, doses or treatment |  |
| AssayFileCellBasedScreen | cellType | assayCellType | adopted | both | 40 rows | NF 35, mapped to CL |
| AssayFileCellBasedScreen | cellType | assayCellType | fusion_name |  |  |  |

## Value lists by field

Fields that carry a list. Fields with no list are free text, constants, or pending (see the loss report).

| Template | Field | List | Values | sage | new | namo | curator | Fusion exact | Fusion close |
|---|---|---|---|---|---|---|---|---|---|
| PortalNAMs | development_status | CURATOR enum | 4 | 0 | 0 | 0 | 4 | 0 | 0 |
| PortalNAMs | namo_class | NAMO class names in the mapping, not a schema enum | 16 | 0 | 0 | 16 | 0 | 0 | 0 |
| PortalNAMs | organism | CURATOR enum | 13 | 0 | 0 | 0 | 13 | 0 | 0 |
| PortalNAMs | access_type | CURATOR enum | 3 | 0 | 0 | 0 | 3 | 0 | 0 |
| PortalDatasets | assay | CURATOR enum | 206 | 0 | 0 | 0 | 206 | 0 | 0 |
| PortalDatasets | data_type | CURATOR enum | 60 | 0 | 0 | 0 | 60 | 0 | 0 |
| PortalDatasets | species | CURATOR enum | 13 | 0 | 0 | 0 | 13 | 0 | 0 |
| PortalDatasets | format | CURATOR enum | 128 | 0 | 0 | 0 | 128 | 0 | 0 |
| PortalDatasets | repository | CURATOR enum | 5 | 0 | 0 | 0 | 5 | 0 | 0 |
| PortalDatasets | access_type | CURATOR enum | 3 | 0 | 0 | 0 | 3 | 0 | 0 |
| PortalPeople | role | CURATOR enum | 6 | 0 | 0 | 0 | 6 | 0 | 0 |
| PortalPublications | data_type | CURATOR enum | 60 | 0 | 0 | 0 | 60 | 0 | 0 |
| PortalPublications | assay | CURATOR enum | 206 | 0 | 0 | 0 | 206 | 0 | 0 |
| PortalLandscape | dataset_assay | CURATOR enum | 206 | 0 | 0 | 0 | 206 | 0 | 0 |
| PortalLandscape | dataset_species | CURATOR enum | 13 | 0 | 0 | 0 | 13 | 0 | 0 |
| PortalLandscape | dataset_file_format | CURATOR enum | 128 | 0 | 0 | 0 | 128 | 0 | 0 |
| PortalLandscape | dataset_category | CURATOR enum | 60 | 0 | 0 | 0 | 60 | 0 | 0 |
| PortalLandscape | dataset_processing_level | CURATOR enum | 7 | 0 | 0 | 0 | 7 | 0 | 0 |
| PortalLandscape | file_ratio_unit | CURATOR enum | 3 | 0 | 0 | 0 | 3 | 0 | 0 |
| NAMModelSystem | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| NAMModelSystem | namoModelClass | NAMO classes | 10 | 0 | 0 | 10 | 0 | 0 | 0 |
| NAMModelSystem | species | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| NAMModelSystem | organ | Sage list | 28 | 28 | 0 | 0 | 0 | 17 | 3 |
| NAMModelSystem | tissue | Sage list | 93 | 93 | 0 | 0 | 0 | 51 | 8 |
| NAMModelSystem | sex | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| NAMModelSystem | ageUnit | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| NAMModelSystem | diagnosis | Sage list | 16 | 16 | 0 | 0 | 0 | 11 | 1 |
| NAMModelSystem | differentiationMethod | Sage list | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| NAMModelSystem | threeDArchitecture | NAMO enum | 6 | 0 | 0 | 6 | 0 | 0 | 0 |
| NAMModelSystem | microfluidicArchitecture | NAMO enum | 6 | 0 | 0 | 6 | 0 | 0 | 0 |
| NAMModelSystem | sensorIntegration | NAMO enum | 9 | 0 | 0 | 9 | 0 | 0 | 0 |
| NAMModelSystem | cocultureConfiguration | NAMO enum | 5 | 0 | 0 | 5 | 0 | 0 | 0 |
| NAMInSilicoModel | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| NAMInSilicoModel | namoModelClass | NAMO classes | 6 | 0 | 0 | 6 | 0 | 0 | 0 |
| NAMInSilicoModel | programmingLanguage | Sage list | 9 | 9 | 0 | 0 | 0 | 0 | 0 |
| NAMInSilicoModel | mlAlgorithm | NAMO enum | 10 | 0 | 0 | 10 | 0 | 0 | 0 |
| NAMInSilicoModel | featureTypes | NAMO enum | 9 | 0 | 0 | 9 | 0 | 0 | 0 |
| NAMInSilicoModel | modelInterpretability | NAMO enum | 4 | 0 | 0 | 4 | 0 | 0 | 0 |
| NAMInSilicoModel | twinScope | NAMO enum | 5 | 0 | 0 | 5 | 0 | 0 | 0 |
| NAMInSilicoModel | compartmentTypes | NAMO enum | 12 | 0 | 0 | 12 | 0 | 0 | 0 |
| AssayFileRNASeq | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | assay | Sage list | 303 | 303 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | dataType | Sage list | 58 | 58 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | dataSubtype | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | fileFormat | Sage list | 213 | 213 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | processingLevel | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | species | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | platform | Sage list | 223 | 223 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | libraryPreparationMethod | Sage list with NF values merged | 38 | 38 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | runType | Sage list | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | nucleicAcidSource | Sage list | 12 | 12 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | singleCellIsolationMethod | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | dissociationMethod | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | alignmentReference | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | cellType | Sage list | 35 | 35 | 0 | 0 | 0 | 4 | 1 |
| AssayFileRNASeq | genePerturbationTechnology | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | genePerturbationType | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | specimenPreparationMethod | Sage list | 9 | 9 | 0 | 0 | 0 | 0 | 0 |
| AssayFileRNASeq | libraryPrep | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | assay | Sage list | 303 | 303 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | dataType | Sage list | 58 | 58 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | dataSubtype | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | fileFormat | Sage list | 213 | 213 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | processingLevel | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | species | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | platform | Sage list | 223 | 223 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | libraryPreparationMethod | Sage list with NF values merged | 38 | 38 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | runType | Sage list | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | nucleicAcidSource | Sage list | 12 | 12 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | singleCellIsolationMethod | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | dissociationMethod | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | alignmentReference | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | cellType | Sage list | 35 | 35 | 0 | 0 | 0 | 4 | 1 |
| AssayFileSingleCellRNASeq | genePerturbationTechnology | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | genePerturbationType | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | specimenPreparationMethod | Sage list | 9 | 9 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleCellRNASeq | libraryPrep | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | assay | Sage list | 303 | 303 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | dataType | Sage list | 58 | 58 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | dataSubtype | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | fileFormat | Sage list | 213 | 213 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | processingLevel | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | species | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | platform | Sage list | 223 | 223 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | libraryPrepMethod | Sage list with ARK values merged | 61 | 61 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | runType | Sage list | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | nucleicAcidSource | Sage list | 12 | 12 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | singleCellIsolationMethod | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | dissociationMethod | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | alignmentReference | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | cellType | Sage list | 35 | 35 | 0 | 0 | 0 | 4 | 1 |
| AssayFileSingleNucleusRNASeq | genePerturbationTechnology | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | genePerturbationType | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | specimenPreparationMethod | Sage list | 9 | 9 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusRNASeq | libraryPrep | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | assay | Sage list plus new landscape values | 304 | 303 | 1 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | dataType | Sage list | 58 | 58 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | dataSubtype | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | fileFormat | Sage list | 213 | 213 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | processingLevel | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | species | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | platform | Sage list | 223 | 223 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | libraryPrepMethod | Sage list with ARK values merged | 61 | 61 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | runType | Sage list | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | nucleicAcidSource | Sage list | 12 | 12 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | singleCellIsolationMethod | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | dissociationMethod | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | alignmentReference | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | cellType | Sage list | 35 | 35 | 0 | 0 | 0 | 4 | 1 |
| AssayFileSingleNucleusATACSeq | genePerturbationTechnology | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | genePerturbationType | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | specimenPreparationMethod | Sage list | 9 | 9 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSingleNucleusATACSeq | libraryPrep | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | assay | Sage list | 303 | 303 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | dataType | Sage list | 58 | 58 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | dataSubtype | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | fileFormat | Sage list | 213 | 213 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | processingLevel | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | species | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | platform | Sage list | 223 | 223 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | libraryPreparationMethod | Sage list with NF values merged | 38 | 38 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | runType | Sage list | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | nucleicAcidSource | Sage list | 12 | 12 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | singleCellIsolationMethod | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | dissociationMethod | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | alignmentReference | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | cellType | Sage list | 35 | 35 | 0 | 0 | 0 | 4 | 1 |
| AssayFileSpatialTranscriptomics | genePerturbationTechnology | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | genePerturbationType | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | specimenPreparationMethod | Sage list | 9 | 9 | 0 | 0 | 0 | 0 | 0 |
| AssayFileSpatialTranscriptomics | libraryPrep | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | assay | Sage list | 303 | 303 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | dataType | Sage list | 58 | 58 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | dataSubtype | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | fileFormat | Sage list | 213 | 213 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | processingLevel | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | species | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | platform | Sage list | 223 | 223 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | libraryPreparationMethod | Sage list | 20 | 20 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | runType | Sage list | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | nucleicAcidSource | Sage list | 12 | 12 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | singleCellIsolationMethod | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | dissociationMethod | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | alignmentReference | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | cellType | Sage list | 35 | 35 | 0 | 0 | 0 | 4 | 1 |
| AssayFileOtherSequencing | genePerturbationTechnology | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | genePerturbationType | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | specimenPreparationMethod | Sage list | 9 | 9 | 0 | 0 | 0 | 0 | 0 |
| AssayFileOtherSequencing | libraryPrep | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMicroscopy | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMicroscopy | assay | Sage list plus new landscape values | 306 | 303 | 3 | 0 | 0 | 0 | 0 |
| AssayFileMicroscopy | dataType | Sage list | 58 | 58 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMicroscopy | dataSubtype | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMicroscopy | fileFormat | Sage list | 213 | 213 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMicroscopy | processingLevel | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMicroscopy | species | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMicroscopy | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMicroscopy | platform | Sage list | 223 | 223 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMicroscopy | imagingAssayType | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMicroscopy | stain | Fusion list pending; HTAN2 values added | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMicroscopy | cellType | Sage list | 35 | 35 | 0 | 0 | 0 | 4 | 1 |
| AssayFileMicroscopy | specimenPreparationMethod | Sage list | 9 | 9 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMicroscopy | immersion | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileImmunoMicroscopy | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| AssayFileImmunoMicroscopy | assay | Sage list | 303 | 303 | 0 | 0 | 0 | 0 | 0 |
| AssayFileImmunoMicroscopy | dataType | Sage list | 58 | 58 | 0 | 0 | 0 | 0 | 0 |
| AssayFileImmunoMicroscopy | dataSubtype | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileImmunoMicroscopy | fileFormat | Sage list plus new landscape values | 214 | 213 | 1 | 0 | 0 | 0 | 0 |
| AssayFileImmunoMicroscopy | processingLevel | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileImmunoMicroscopy | species | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileImmunoMicroscopy | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| AssayFileImmunoMicroscopy | platform | Sage list | 223 | 223 | 0 | 0 | 0 | 0 | 0 |
| AssayFileImmunoMicroscopy | imagingAssayType | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileImmunoMicroscopy | stain | Fusion list pending; HTAN2 values added | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileImmunoMicroscopy | cellType | Sage list | 35 | 35 | 0 | 0 | 0 | 4 | 1 |
| AssayFileImmunoMicroscopy | specimenPreparationMethod | Sage list | 9 | 9 | 0 | 0 | 0 | 0 | 0 |
| AssayFileImmunoMicroscopy | immersion | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileDigitalPathology | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| AssayFileDigitalPathology | assay | Sage list | 303 | 303 | 0 | 0 | 0 | 0 | 0 |
| AssayFileDigitalPathology | dataType | Sage list | 58 | 58 | 0 | 0 | 0 | 0 | 0 |
| AssayFileDigitalPathology | dataSubtype | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileDigitalPathology | FILE_FORMAT | Sage list | 213 | 213 | 0 | 0 | 0 | 0 | 0 |
| AssayFileDigitalPathology | processingLevel | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileDigitalPathology | SPECIES | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileDigitalPathology | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| AssayFileDigitalPathology | platform | Sage list | 223 | 223 | 0 | 0 | 0 | 0 | 0 |
| AssayFileDigitalPathology | imagingAssayType | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileDigitalPathology | stain | Fusion list pending; HTAN2 values added | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileDigitalPathology | cellType | Sage list | 35 | 35 | 0 | 0 | 0 | 4 | 1 |
| AssayFileDigitalPathology | specimenPreparationMethod | Sage list | 9 | 9 | 0 | 0 | 0 | 0 | 0 |
| AssayFileDigitalPathology | IMMERSION | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMassSpectrometry | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMassSpectrometry | assay | Sage list | 303 | 303 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMassSpectrometry | dataType | Sage list | 58 | 58 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMassSpectrometry | dataSubtype | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMassSpectrometry | fileFormat | Sage list | 213 | 213 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMassSpectrometry | processingLevel | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMassSpectrometry | species | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMassSpectrometry | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMassSpectrometry | platform | Sage list | 223 | 223 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMassSpectrometry | dataCollectionMode | Sage list | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| AssayFileMassSpectrometry | proteinExtractSource | Sage list | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| AssayFileFlowCytometry | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| AssayFileFlowCytometry | assay | Sage list | 303 | 303 | 0 | 0 | 0 | 0 | 0 |
| AssayFileFlowCytometry | dataType | Sage list | 58 | 58 | 0 | 0 | 0 | 0 | 0 |
| AssayFileFlowCytometry | dataSubtype | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileFlowCytometry | fileFormat | Sage list | 213 | 213 | 0 | 0 | 0 | 0 | 0 |
| AssayFileFlowCytometry | processingLevel | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileFlowCytometry | species | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileFlowCytometry | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| AssayFileFlowCytometry | platform | Sage list | 223 | 223 | 0 | 0 | 0 | 0 | 0 |
| AssayFileFlowCytometry | timepointUnit | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileFlowCytometry | cellType | Sage list | 35 | 35 | 0 | 0 | 0 | 4 | 1 |
| AssayFileElectrophysiology | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| AssayFileElectrophysiology | assay | Sage list | 303 | 303 | 0 | 0 | 0 | 0 | 0 |
| AssayFileElectrophysiology | dataType | Sage list | 58 | 58 | 0 | 0 | 0 | 0 | 0 |
| AssayFileElectrophysiology | dataSubtype | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileElectrophysiology | fileFormat | Sage list | 213 | 213 | 0 | 0 | 0 | 0 | 0 |
| AssayFileElectrophysiology | processingLevel | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileElectrophysiology | species | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileElectrophysiology | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| AssayFileElectrophysiology | platform | Sage list | 223 | 223 | 0 | 0 | 0 | 0 | 0 |
| AssayFileElectrophysiology | recordingSource | Sage list | 5 | 5 | 0 | 0 | 0 | 0 | 0 |
| AssayFileElectrophysiology | timepointUnit | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileCellBasedScreen | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| AssayFileCellBasedScreen | assay | Sage list | 303 | 303 | 0 | 0 | 0 | 0 | 0 |
| AssayFileCellBasedScreen | dataType | Sage list | 58 | 58 | 0 | 0 | 0 | 0 | 0 |
| AssayFileCellBasedScreen | dataSubtype | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileCellBasedScreen | fileFormat | Sage list | 213 | 213 | 0 | 0 | 0 | 0 | 0 |
| AssayFileCellBasedScreen | processingLevel | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileCellBasedScreen | species | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileCellBasedScreen | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| AssayFileCellBasedScreen | platform | Sage list | 223 | 223 | 0 | 0 | 0 | 0 | 0 |
| AssayFileCellBasedScreen | timepointUnit | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileCellBasedScreen | cellType | Sage list | 35 | 35 | 0 | 0 | 0 | 4 | 1 |
| AssayFileClinicalData | resourceType | Sage list | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| AssayFileClinicalData | assay | Sage list | 303 | 303 | 0 | 0 | 0 | 0 | 0 |
| AssayFileClinicalData | dataType | Sage list | 58 | 58 | 0 | 0 | 0 | 0 | 0 |
| AssayFileClinicalData | dataSubtype | Sage list | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| AssayFileClinicalData | fileFormat | Sage list | 213 | 213 | 0 | 0 | 0 | 0 | 0 |
| AssayFileClinicalData | processingLevel | Sage list | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| AssayFileClinicalData | species | Sage list | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| AssayFileClinicalData | modelSystemName | Sage list | 809 | 809 | 0 | 0 | 0 | 0 | 0 |
| AssayFileClinicalData | platform | Sage list | 223 | 223 | 0 | 0 | 0 | 0 | 0 |

The current landscape holds 281 rows in these families: AssayFileCellBasedScreen 54, AssayFileClinicalData 6, AssayFileDigitalPathology 5, AssayFileElectrophysiology 5, AssayFileFlowCytometry 7, AssayFileImmunoMicroscopy 19, AssayFileMassSpectrometry 17, AssayFileMicroscopy 32, AssayFileOtherSequencing 17, AssayFileRNASeq 14, AssayFileSingleCellRNASeq 13, AssayFileSingleNucleusATACSeq 20, AssayFileSingleNucleusRNASeq 24, AssayFileSpatialTranscriptomics 8, NAMInSilicoModel 37, unassigned 3.

## Examples

| Template | Written | Row | Note |
|---|---|---|---|
| NAMModelSystem | yes | BWH-Musculoskeletal-001-a |  |
| NAMInSilicoModel | yes | BWH-Musculoskeletal-008-cell-packing-atlas-insilico-a | skipped 1 earlier rows |
| AssayFileRNASeq | yes | BWH-Musculoskeletal-003-rnaseq-a |  |
| AssayFileSingleCellRNASeq | yes | BWH-Musculoskeletal-003-scrna-a |  |
| AssayFileSingleNucleusRNASeq | yes | CCHMC-GIDiseases-001-snrna-a |  |
| AssayFileSingleNucleusATACSeq | yes | CCHMC-GIDiseases-001-snatac-a |  |
| AssayFileSpatialTranscriptomics | yes | CCHMC-GIDiseases-012-a |  |
| AssayFileOtherSequencing | yes | BWH-Musculoskeletal-017-atac-homosapiens-a |  |
| AssayFileMicroscopy | yes | BWH-Musculoskeletal-001-a |  |
| AssayFileImmunoMicroscopy | yes | BWH-Musculoskeletal-004-if-a |  |
| AssayFileDigitalPathology | yes | BWH-Musculoskeletal-002-histo-a |  |
| AssayFileMassSpectrometry | yes | BWH-Musculoskeletal-010-articular-cartilage-organoids-ms-a |  |
| AssayFileFlowCytometry | yes | CCHMC-GIDiseases-003-flow-a |  |
| AssayFileElectrophysiology | yes | JHU-OrganoidIntelligence-001 |  |
| AssayFileCellBasedScreen | yes | BWH-Musculoskeletal-007-articular-cartilage-organoids-viab-a |  |
| AssayFileClinicalData | yes | CCHMC-GIDiseases-ibd-intestinal-biopsies-clin-a |  |
