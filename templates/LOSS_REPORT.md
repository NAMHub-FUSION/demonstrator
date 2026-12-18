# Loss report, release 0.2.0

What the projection could not carry, counted from the inputs of this release.

## Keywords

Templates use only keywords that Synapse lists and that the pinned Sage schemas use (19: $id, $schema, additionalProperties, allOf, anyOf, const, description, enum, format, if, items, maximum, minimum, not, pattern, required, then, title, type). `default`, `maxLength`, `else`, `$defs` and the like are therefore not used.

## CURATOR slots

- Slots with no NDHCC source in the CURATOR LinkML (0): none.
- Slots CURATOR maps only to an NDHCC class, so they are bound at element level and not to a slot IRI (10): PortalStudies.study_id, PortalNAMs.study_id, PortalNAMs.access_type, PortalNAMs.access_requirements, PortalNAMs.portal_display, PortalDatasets.study_id, PortalDatasets.access_type, PortalPeople.study_id, PortalPeople.portal_display, PortalPublications.study_id.
- `ifabsent` defaults are not carried (the keyword `default` is outside the Sage set): portal_display.
- CURATOR enum labels are the permissible values' titles (for example `Level 1`); Sage's canonical label (`Level1`) is in the CURATOR annotations and is not used in the catalogue templates.

## Value lists

- Fields whose values the Fusion KG is to supply carry no list in this release (35): AssayFileCellBasedScreen.compoundDoseUnit, AssayFileCellBasedScreen.compoundName, AssayFileCellBasedScreen.readout, AssayFileDigitalPathology.compoundDoseUnit, AssayFileDigitalPathology.compoundName, AssayFileDigitalPathology.microscope, AssayFileElectrophysiology.recordingTechnique, AssayFileFlowCytometry.compoundDoseUnit, AssayFileFlowCytometry.compoundName, AssayFileFlowCytometry.readout, AssayFileImmunoMicroscopy.compoundDoseUnit, AssayFileImmunoMicroscopy.compoundName, AssayFileImmunoMicroscopy.microscope, AssayFileMassSpectrometry.compoundDoseUnit, AssayFileMassSpectrometry.compoundName, AssayFileMassSpectrometry.detectionMethod, AssayFileMicroscopy.compoundDoseUnit, AssayFileMicroscopy.compoundName, AssayFileMicroscopy.microscope, AssayFileOtherSequencing.compoundDoseUnit, AssayFileOtherSequencing.compoundName, AssayFileRNASeq.compoundDoseUnit, AssayFileRNASeq.compoundName, AssayFileSingleCellRNASeq.compoundDoseUnit, AssayFileSingleCellRNASeq.compoundName, AssayFileSingleNucleusATACSeq.compoundDoseUnit, AssayFileSingleNucleusATACSeq.compoundName, AssayFileSingleNucleusRNASeq.compoundDoseUnit, AssayFileSingleNucleusRNASeq.compoundName, AssayFileSpatialTranscriptomics.compoundDoseUnit, AssayFileSpatialTranscriptomics.compoundName, NAMModelSystem.cellTypes, NAMModelSystem.lifeStage, NAMModelSystem.organModeled, NAMModelSystem.strain.
- Fields whose list is yet to be minted carry no list (12): AssayFileCellBasedScreen.plateFormat, AssayFileCellBasedScreen.reporterGene, AssayFileElectrophysiology.electrodeType, AssayFileFlowCytometry.plateFormat, AssayFileFlowCytometry.reporterGene, AssayFileMassSpectrometry.isMultiplexed, AssayFileOtherSequencing.libraryStrand, AssayFileRNASeq.libraryStrand, AssayFileSingleCellRNASeq.libraryStrand, AssayFileSingleNucleusATACSeq.libraryStrand, AssayFileSingleNucleusRNASeq.libraryStrand, AssayFileSpatialTranscriptomics.libraryStrand.
- Fusion terms exist only for inherited Sage values whose value set the SSSOM file binds; 37 of its 41 sets are reached from the pinned Sage lists by the set id, 4 are not.

## Landscape values against the Sage lists

- assay: 31 declared, 26 in a Sage list, 5 in none (calcium imaging, electron microscopy, second harmonic generation imaging, single-nucleus ATAC-seq, Unknown); 1 are in no template.
- dataType: 21 declared, 19 in a Sage list, 2 in none (model, quantified gene expression); 2 are in no template.
- fileFormat: 25 declared, 23 in a Sage list, 2 in none (Github Repo, Jupyter notebook); 1 are in no template.
- processingLevel: 7 declared, 7 in a Sage list, 0 in none (none); 0 are in no template.
- species: 2 declared, 1 in a Sage list, 1 in none (Unknown); 1 are in no template.

Values of rows in no assay family (3 rows) are carried by no assay-family template.

## NAMO

- A record classed at a branch (CellularSystem, MicrophysiologicalSystem, InSilicoModel) may not carry a class-specific field.
- The class lists hold NAMO's material model classes and the two material branches in the model-system template, and NAMO's in silico classes and the branch InSilicoModel in the in silico template.
- `PortalNAMs.namo_class` stays a string, as in CURATOR; the NAMO class names it may hold are listed in its mapping.

## Text only

Curator's grid holds every cell as text, so every property is a string or an array of string. A field whose source type was integer, number or boolean carries a pattern that keeps the check in text (13): NAMModelSystem.age, AssayFileRNASeq.readLength, AssayFileSingleCellRNASeq.readLength, AssayFileSingleNucleusRNASeq.readLength, AssayFileSingleNucleusATACSeq.readLength, AssayFileSpatialTranscriptomics.readLength, AssayFileOtherSequencing.readLength, AssayFileMicroscopy.nominalMagnification, AssayFileImmunoMicroscopy.nominalMagnification, AssayFileDigitalPathology.NOMINAL_MAGNIFICATION, AssayFileFlowCytometry.experimentalTimepoint, AssayFileElectrophysiology.experimentalTimepoint, AssayFileCellBasedScreen.experimentalTimepoint.
- Required text fields with no list or pattern carry the pattern `\S` (Sage's linkml-curator non_blank_required) (0): none.
- On a required array the pattern is on its items; an empty array still validates, since `minItems` is outside the Sage keyword set.

## Mirrors

Sage fields of each mirrored template that the mirror does not carry (not adopted, or not ruled on):

- AssayFileRNASeq (NF RNASeqTemplate, 21 of 41 carried): experimentalCondition, isCellLine, isPrimaryCell, age, ageUnit, aliquotID, antibodyID, batchID, diagnosis, geneticReagentID, individualID, nf1Genotype, nf2Genotype, organ, readDepth, readPair, sex, specimenType, targetDepth, tumorType.
- AssayFileSingleCellRNASeq (NF ScRNASeqTemplate, 22 of 43 carried): experimentalCondition, age, ageUnit, aliquotID, antibodyID, auxiliaryAsset, batchID, cellID, diagnosis, geneticReagentID, individualID, isCellLine, libraryKitID, nf1Genotype, nf2Genotype, organ, readDepth, readPair, sex, targetDepth, tumorType.
- AssayFileSingleNucleusRNASeq (ARK SnRNASeqAssayMetadataTemplate, 5 of 17 carried): biospecimenID, customAlignmentReferenceSynID, dataCollectionBatch, demultiplexMethod, inputCellCount, libraryID, percentCellViability, sampleProcessingBatch, sequencingSaturation, softwareAndVersion, specimenModality, totalReads.
- AssayFileSingleNucleusATACSeq (ARK SnATACseqAssayMetadataTemplate, 5 of 17 carried): biospecimenID, customAlignmentReferenceSynID, dataCollectionBatch, demultiplexMethod, inputCellCount, libraryID, percentCellViability, sampleProcessingBatch, sequencingSaturation, softwareAndVersion, specimenModality, totalReads.
- AssayFileSpatialTranscriptomics (NF SpatialTranscriptomicsSequencingTemplate, 14 of 31 carried): captureArea, visiumslideID, cytassistSample, probeSet, specimenType, age, ageUnit, aliquotID, antibodyID, diagnosis, geneticReagentID, individualID, nf1Genotype, nf2Genotype, organ, sex, tumorType.
- AssayFileMicroscopy (NF MicroscopyAssayTemplate, 13 of 30 carried): lensAperture, workingDistance, workingDistanceUnit, antibodyID, aliquotID, age, ageUnit, assayTarget, auxiliaryAsset, diagnosis, geneticReagentID, individualID, nf1Genotype, nf2Genotype, organ, sex, tumorType.
- AssayFileImmunoMicroscopy (NF ImmunoMicroscopyTemplate, 14 of 35 carried): antibodyID, age, ageUnit, aliquotID, assayTarget, auxiliaryAsset, diagnosis, geneticReagentID, individualID, lensAperture, modelAge, modelAgeUnit, modelSex, modelSpecies, nf1Genotype, nf2Genotype, organ, sex, tumorType, workingDistance, workingDistanceUnit.
- AssayFileDigitalPathology (HTAN2 HTAN.DigitalPathologyData, 5 of 28 carried): ANNOTATION_TYPE, CITATION_OR_DOI, DE_IDENTIFICATION_METHOD_DESCRIPTION, DE_IDENTIFICATION_METHOD_TYPE, DE_IDENTIFICATION_SOFTWARE, DE_IDENTIFIED, EXPERIMENTAL_STRATEGY_AND_DATA_SUBTYPES, FILENAME, HAS_ANNOTATIONS, HAS_SLIDE_LABEL, HTAN_DATA_FILE_ID, HTAN_PARENT_ID, IMAGE_MODALITY, IMAGING_EQUIPMENT_MANUFACTURER, IMAGING_EQUIPMENT_MODEL, IMAGING_PROTOCOL, IMAGING_SOFTWARE, LENS_NUMERICAL_APERTURE, LICENSE, PASSED_QC, QC_COMMENT, SLIDE_LABEL_REDACTED, STAINING_METHOD.
- AssayFileMassSpectrometry (NF MassSpecAssayTemplate, 12 of 24 carried): age, ageUnit, aliquotID, antibodyID, diagnosis, geneticReagentID, individualID, nf1Genotype, nf2Genotype, organ, sex, tumorType.
- AssayFileFlowCytometry (NF FlowCytometryTemplate, 9 of 21 carried): auxiliaryAsset, age, ageUnit, antibodyID, diagnosis, geneticReagentID, individualID, nf1Genotype, nf2Genotype, organ, sex, tumorType.
- AssayFileElectrophysiology (NF ElectrophysiologyAssayTemplate, 11 of 26 carried): bodySite, cellType, experimentalCondition, auxiliaryAsset, age, ageUnit, antibodyID, diagnosis, geneticReagentID, individualID, nf1Genotype, nf2Genotype, organ, sex, tumorType.
- AssayFileClinicalData (NF ClinicalAssayTemplate, 7 of 25 carried): experimentalFactor, experimentalCondition, experimentalTimepoint, timepointUnit, compoundName, compoundDose, compoundDoseUnit, age, ageUnit, antibodyID, diagnosis, geneticReagentID, individualID, nf1Genotype, nf2Genotype, organ, sex, tumorType.

## Not verified here

The Synapse keyword list and the identifier form were pinned from Synapse's REST documentation as read on 2026-11-09; the generator makes no network call and does not verify them. Sage's own dry-run is the test.
