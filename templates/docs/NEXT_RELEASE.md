# Next release (0.3.0)

Release 0.2.0 ships the templates in Sage's names. The next release makes NAMHub LinkML v2.0 the master of every field and value and projects the templates from it. These are the items it carries.

## 1. LinkML v2.0 mastership

Every template field becomes a LinkML v2.0 slot, with its provenance (the Sage template and property it came from) in an extension module; modality subclasses of the ISA Assay and Dataset classes hold the assay-specific slots; NAMO bindings are reused, never duplicated; Sage's names appear only in a projection profile, and the model's slot and class names are NAMHub names, with Sage names cited in descriptions as provenance.

Today 57 distinct fields, by NAMHub name (284 template fields across 16 templates), exist only in the template plan, bound to no LinkML v2.0 slot: `age`, `ageUnit`, `assayCellType`, `channel`, `comments`, `compound`, `compoundDose`, `concentrationUnit`, `dataCollectionMode`, `dataSubtype`, `detectionMethod`, `diagnosis`, `dissociationMethod`, `electrodeType`, `experimentalTimepoint`, `genePerturbationTechnology`, `genePerturbationType`, `genePerturbed`, `imagingAssayType`, `immersion`, `isMultiplexed`, `libraryPrep`, `libraryPreparationMethod`, `libraryStrand`, `magnification`, `microscope`, `modelSystemName`, `nucleicAcidSource`, `objective`, `organ`, `parentSpecimenID`, `plateFormat`, `platform`, `programmingLanguage`, `proteinExtractSource`, `readLength`, `readout`, `recordingSource`, `recordingTechnique`, `referenceGenome`, `reporter`, `resourceType`, `runType`, `sex`, `singleCellIsolationMethod`, `softwareType`, `species`, `specimenID`, `specimenPreparationMethod`, `stain`, `timepointUnit`, `tissue`, `toolDoi`, `toolHomepage`, `toolLicense`, `toolType`, `toolVersion`.

## 2. Near-duplicate Sage values

203 Sage labels in 100 groups differ from another label of the same list only by case or punctuation (103 beyond one per group; fields `assay`, `assayCellType`, `fileFormat`, `libraryPreparationMethod`, `modelSystemName`, `platform`, `programmingLanguage`). They are kept exactly, to stay faithful to Sage, and are listed in [NEAR_DUPLICATE_VALUES.md](NEAR_DUPLICATE_VALUES.md). The next release records each group on every member as aliases (skos:altLabel) in LinkML; normalisation is to be decided with Sage after discussion.

## 3. The cell-type split

The model-system template's `cellTypes` holds Cell Ontology classes: it describes the model's design (NAMO). The assay templates' `cellType` holds record-level labels from Sage (fusionLabel `assayCellType`): 35 values, of which 4 map to a Cell Ontology class by exactMatch and 1 more by closeMatch through the committed bindings (across all pinned Sage cell-type lists, 6 of 47 by exactMatch and 2 more by closeMatch). The next release gives the assay field its own NAMHub name and value scheme, each value linked to a Cell Ontology class by exactMatch or closeMatch where one is known; values with none get knowledge-graph label proposals under decision 721 (deterministic first, machine proposals marked, none promoted without review).

## 4. Other open items

1. Assay template scope: each assay data file template carries its NAMHub fields and the ruled additions; Sage fields neither adopted nor declined (age, sex, organ, diagnosis, individualID and others) are not carried, so each covers part of the Sage template it extends (figures in the provenance matrix).
2. Ruled additions named 0.1.0 templates; they are applied to those templates' successors (imaging to AssayFileMicroscopy, AssayFileImmunoMicroscopy and AssayFileDigitalPathology; sequencing to the six sequencing templates; cell-based to AssayFileCellBasedScreen and AssayFileFlowCytometry).
3. Imaging assays Sage's mapping does not place (brightfield, electron, calcium and second harmonic generation imaging) go to AssayFileMicroscopy; single-nucleus ATAC-seq goes to AssayFileSingleNucleusATACSeq.
4. AssayFileClinicalData carries only the common header; Sage's compound and timepoint fields there are not ruled.
5. AssayFileDigitalPathology uses HTAN's upper-case names (FILE_FORMAT, SPECIES, OBJECTIVE, NOMINAL_MAGNIFICATION, IMMERSION), with the NAMHub name as fusionLabel.
6. AssayFileOtherSequencing keeps libraryPreparationMethod with its 20 AD values; NF's 25 kit values are merged only in AssayFileRNASeq, AssayFileSingleCellRNASeq and AssayFileSpatialTranscriptomics.
7. Where a stated list is missing from the Sage template a file template extends (immersion in AssayFileImmunoMicroscopy), the list comes from the NF template that has it.
8. stain keeps its pending Fusion list with HTAN2's 14 staining methods as its values.
9. AssayFileElectrophysiology has no cellType, though NF's template has one.
10. Numeric and boolean fields are text with a pattern; booleans are true or false, where Sage uses Yes and No.
11. A required array carries its non-blank pattern on its items; an empty array still validates.
12. The templates require only Component; some Sage templates require eleven fields.
13. The crosswalk from landscape spellings to labels compares letters and digits, so within a near-duplicate group it takes the first label, and it does not tell NeuN+ from NeuN-.
14. The ARK and HTAN2 sources are pinned by the commit and path recorded at fetch time, not verified against their repositories.
15. The Synapse keyword list and identifier form are pinned from Synapse's documentation and are not verified by this release; Sage's dry-run is the test.
