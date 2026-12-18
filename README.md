# NAMHub package for Sage, 1.0.0

## 1. What this package is

This folder gathers what NAMHub offers Sage for the NAMHub portal. It holds the Synapse templates of release 0.2.0. It holds the NAMHub data landscape survey of 2026-11-08 as records in NAMHub LinkML v2.0, with the model needed to read them. The records cover 7 TDCs and 281 current survey rows. The records are the master. The ISA-JSON documents, the ISA-to-NAMO view, the role-distinct descriptors and the gap analysis are read from them. The package holds 233 files in 9 parts, beside this page, its figures and its manifests. Every file is listed with its checksum in `PACKAGE_MANIFEST.json` and `MANIFEST.sha256`.

The full documentation is [the NAMs Fusion Pipeline Manifest](manifest/NFP-MVP1-MANIFEST.html). Its Parts VIII and IX and Appendices F to M explain this package.

## 2. Templates for Synapse

[Open the template documentation](templates/docs/index.html). Release 0.2.0 holds 16 templates and 7 portal mappings. The 2 NAM description templates describe the model behind a NAM. The 14 assay data file templates describe the files of one kind of assay; each is bound to the folder that receives the files. The portal mappings map Sage's portal tables to NAMHub fields.

## 3. The landscape as NAMHub records

### 3.1 The v2 records (the master)

[records/NAMHUB_RELEASE.yaml](records/NAMHUB_RELEASE.yaml) holds the records in YAML. It is valid against NAMHub LinkML v2.0 ([model/namhub_v2/namhub.yaml](model/namhub_v2/namhub.yaml)). It holds 7 investigations (one per TDC), 36 NAM studies, 196 assays and 278 datasets. They are read from 278 of the 281 current survey rows; 3 rows are not placed until their identifiers are corrected. The NAMs are 25 in vitro cellular systems, 8 composite NAMs and 3 in silico models.

`FINDINGS.json` lists what the reading noticed: 188 spelling crosswalks, 16 information gaps, 3 rows refused for an unregistered identifier prefix and 1 source fact. `CONTINUITY.json` says how each record relates to the previous release.

To check the records against the model:

```
linkml-validate -s model/namhub_v2/namhub.yaml -C NAMHubRelease records/NAMHUB_RELEASE.yaml
```

### 3.2 ISA-JSON documents

[isa-json/](isa-json/ISA_JSON.md) holds 7 ISA-JSON documents, one per TDC. Together they hold 36 studies, 196 assays and 278 data files. The NAMO classification of a study is written as a design descriptor: 38 annotations on 32 studies. Every classification is machine-proposed and stands until a curator reviews it. Every survey fact is a plan the TDC declared, not an observation.

### 3.3 The ISA-to-NAMO view

[isa-namo-view/](isa-namo-view/ISA_NAMO_VIEW.html) reads each current survey row as ISA and proposes a NAMO class for it. Of 281 rows, 278 are placed. There are 216 proposals; 62 placed rows have no NAMO cue, and 21 reach only an abstract NAMO class. The view makes 38 classification assertions. Every proposal is machine-made and awaits curator review. The templates carry a copy of this view.

## 4. Role-distinct descriptors

[descriptors/](descriptors/DESCRIPTORS.md) keeps apart values that name the same kind of thing in different roles. Where a model's cells came from is kept apart from what the model represents. A donor's diagnosis is kept apart from the disease a model represents. What is put into a model is kept apart from what an assay observes. What an assay measures is kept apart from the technology it uses. A dataset's data type is kept apart from its file format.

It writes 1135 values: 931 from controlled columns and 204 from text. 679 match an ontology term exactly, 213 closely, and 243 are unresolved. All 1135 are plans; 0 are observed. A role nobody stated is left missing, not guessed. The descriptors module is `model/namhub_v2/namhub_descriptors.yaml`; `model/namhub_v2/namhub_descriptors_entry.yaml` reads it with the model, which is unchanged.

To check the descriptors against the model:

```
linkml-validate -s model/namhub_v2/namhub_descriptors_entry.yaml -C NAMHubDescriptorRelease descriptors/DESCRIPTORS.yaml
```

## 5. Gap analysis and collection obligations

[The gap analysis](gap-analysis/GAP_ANALYSIS.html) names, for each TDC, the information the hub cannot yet record from its survey plans. It is not a judgement of the TDC. It counts 3555 collection obligations over 281 current rows. It measures the plans against the model as it stands; the role-distinct descriptors are not yet counted in it.

| Obligation | Count | What it means |
|---|---|---|
| `missing_field` | 579 | A landscape column is empty or holds a placeholder for this row. |
| `namo_field_not_stated` | 2694 | A field that the NAMO class proposed for this row expects, which the landscape does not state. |
| `model_type_not_stated` | 83 | The row names no model type NAMO recognises, or only a general one. |
| `correction` | 20 | The row conflicts with the release's identity or date rules and needs the TDC to correct it. |
| `unresolved_value` | 179 | A value in a controlled column matches no ontology term. |

| TDC | `missing_field` | `namo_field_not_stated` | `model_type_not_stated` | `correction` | `unresolved_value` | total |
|---|---|---|---|---|---|---|
| [BWH-Musculoskeletal](gap-analysis/docs/BWH-Musculoskeletal.md) | 131 | 584 | 18 | 0 | 19 | 752 |
| [CCHMC-GIDiseases](gap-analysis/docs/CCHMC-GIDiseases.md) | 212 | 569 | 59 | 0 | 123 | 963 |
| [JHU-OrganoidIntelligence](gap-analysis/docs/JHU-OrganoidIntelligence.md) | 4 | 112 | 0 | 0 | 7 | 123 |
| [MIT-WomensHealth](gap-analysis/docs/MIT-WomensHealth.md) | 182 | 984 | 0 | 0 | 27 | 1193 |
| [NCATS-FibrosisPathologies](gap-analysis/docs/NCATS-FibrosisPathologies.md) | 15 | 77 | 5 | 18 | 0 | 115 |
| [Stanford-CardiacOrganoids](gap-analysis/docs/Stanford-CardiacOrganoids.md) | 19 | 176 | 1 | 2 | 1 | 199 |
| [TAMU-ChemicalToxicology](gap-analysis/docs/TAMU-ChemicalToxicology.md) | 16 | 192 | 0 | 0 | 2 | 210 |

## 6. Next release

[templates/docs/NEXT_RELEASE.md](templates/docs/NEXT_RELEASE.md) lists what the next templates release (0.3.0) carries. It makes NAMHub LinkML v2.0 the master of every template field and value.

## 7. Sources

The [sources/](sources/landscape-2026-11-08/manifest.csv) folder holds what everything else is read from. The records, the views, the analyses and the templates derive from these files.

- [sources/landscape-2026-11-08/](sources/landscape-2026-11-08/manifest.csv): the data landscape survey files, 13 files, as downloaded from Synapse, with the Synapse listing `manifest.csv`.
- [sources/tdc-abstracts/](sources/tdc-abstracts/TDC_Abstracts_NIH_Reporter.xlsx): the TDC grant abstracts workbook, 1 file.
- [sources/namo-ec7a5fe/](sources/namo-ec7a5fe/MANIFEST.txt): NAMO, the upstream ontology of NAM types, at the pinned upstream version, 6 files.

Each `INPUTS.json` names its inputs by their path in the NAMHub repository. This table gives the package folder for each path.

| Repository path | Package folder |
|---|---|
| `specs/ndhcc` | `model/ndhcc` |
| `specs/ndhcc_v2` | `model/ndhcc_v2` |
| `specs/namhub_v2` | `model/namhub_v2` |
| `records/namhub_v2/landscape-2026-11-08` | `records` |
| `releases/namhub-sage-templates/0.2.0` | `templates` |
| `releases/namhub-v2-isa-namo-view/2026-11-08` | `isa-namo-view` |
| `releases/namhub-v2-isa-json/2026-11-08` | `isa-json` |
| `releases/namhub-v2-descriptors/2026-11-08` | `descriptors` |
| `releases/namhub-v2-gap-analysis/2026-11-08` | `gap-analysis` |
| `references/namhub-v2/*` | `sources/*` |
| `docs/manifest` | `manifest` |

## 8. Errata

`templates/register/README.md` gives a validate example with the template name `NAMHubImagingAssay`, a name from release 0.1.0; use `AssayFileMicroscopy` (or any name in `REGISTRATION_MANIFEST.json`). Corrected in 0.3.0.

## 9. Index of files

Every folder and file in this package, with one line on what it is.

| Path | What it is |
|---|---|
| `./` | The package folder. |
| [COUNTS.json](COUNTS.json) | The package's own figures: files and bytes per part. |
| [MANIFEST.sha256](MANIFEST.sha256) | Checksum of every file in the package, for verification with sha256sum or shasum. |
| [PACKAGE_MANIFEST.json](PACKAGE_MANIFEST.json) | Every file with its size, checksum, the part it belongs to and where it came from. |
| [README.md](README.md) | This page as Markdown. |
| `descriptors/` | Role-distinct descriptors of the records. |
| [descriptors/COUNTS.json](descriptors/COUNTS.json) | The figures of the descriptors. |
| [descriptors/DESCRIPTORS.md](descriptors/DESCRIPTORS.md) | The descriptors explained, slot by slot. |
| [descriptors/DESCRIPTORS.yaml](descriptors/DESCRIPTORS.yaml) | The role-distinct descriptors of the records, valid against the descriptors entry. |
| [descriptors/INPUTS.json](descriptors/INPUTS.json) | The files the descriptors were read from, with checksums. |
| `gap-analysis/` | Gap analysis and collection obligations per TDC. |
| [gap-analysis/COLLECTION_OBLIGATIONS.json](gap-analysis/COLLECTION_OBLIGATIONS.json) | Every collection obligation, per TDC and row, with its type. |
| [gap-analysis/COUNTS.json](gap-analysis/COUNTS.json) | The figures of the gap analysis. |
| [gap-analysis/GAP_ANALYSIS.html](gap-analysis/GAP_ANALYSIS.html) | The gap analysis explained (web page). |
| [gap-analysis/GAP_ANALYSIS.md](gap-analysis/GAP_ANALYSIS.md) | The gap analysis explained (Markdown). |
| [gap-analysis/INPUTS.json](gap-analysis/INPUTS.json) | The files the gap analysis was read from, with checksums. |
| [gap-analysis/UNRESOLVED_MAPPINGS.json](gap-analysis/UNRESOLVED_MAPPINGS.json) | Survey values that match no ontology term yet. |
| [gap-analysis/UNSUPPORTED_CONCEPTS.json](gap-analysis/UNSUPPORTED_CONCEPTS.json) | Survey columns and NAMO fields the model cannot yet carry. |
| `gap-analysis/docs/` | One page of collection obligations per TDC. |
| [gap-analysis/docs/BWH-Musculoskeletal.md](gap-analysis/docs/BWH-Musculoskeletal.md) | Collection obligations of BWH-Musculoskeletal, row by row. |
| [gap-analysis/docs/CCHMC-GIDiseases.md](gap-analysis/docs/CCHMC-GIDiseases.md) | Collection obligations of CCHMC-GIDiseases, row by row. |
| [gap-analysis/docs/JHU-OrganoidIntelligence.md](gap-analysis/docs/JHU-OrganoidIntelligence.md) | Collection obligations of JHU-OrganoidIntelligence, row by row. |
| [gap-analysis/docs/MIT-WomensHealth.md](gap-analysis/docs/MIT-WomensHealth.md) | Collection obligations of MIT-WomensHealth, row by row. |
| [gap-analysis/docs/NCATS-FibrosisPathologies.md](gap-analysis/docs/NCATS-FibrosisPathologies.md) | Collection obligations of NCATS-FibrosisPathologies, row by row. |
| [gap-analysis/docs/Stanford-CardiacOrganoids.md](gap-analysis/docs/Stanford-CardiacOrganoids.md) | Collection obligations of Stanford-CardiacOrganoids, row by row. |
| [gap-analysis/docs/TAMU-ChemicalToxicology.md](gap-analysis/docs/TAMU-ChemicalToxicology.md) | Collection obligations of TAMU-ChemicalToxicology, row by row. |
| [index.html](index.html) | This page. |
| `isa-json/` | One ISA-JSON document per TDC. |
| [isa-json/BWH-Musculoskeletal.isa.json](isa-json/BWH-Musculoskeletal.isa.json) | ISA-JSON of the BWH-Musculoskeletal investigation. |
| [isa-json/CCHMC-GIDiseases.isa.json](isa-json/CCHMC-GIDiseases.isa.json) | ISA-JSON of the CCHMC-GIDiseases investigation. |
| [isa-json/COUNTS.json](isa-json/COUNTS.json) | The figures of the ISA-JSON documents. |
| [isa-json/INPUTS.json](isa-json/INPUTS.json) | The files the ISA-JSON documents were read from, with checksums. |
| [isa-json/ISA_JSON.md](isa-json/ISA_JSON.md) | How each ISA element is read from the records. |
| [isa-json/JHU-OrganoidIntelligence.isa.json](isa-json/JHU-OrganoidIntelligence.isa.json) | ISA-JSON of the JHU-OrganoidIntelligence investigation. |
| [isa-json/MIT-WomensHealth.isa.json](isa-json/MIT-WomensHealth.isa.json) | ISA-JSON of the MIT-WomensHealth investigation. |
| [isa-json/NCATS-FibrosisPathologies.isa.json](isa-json/NCATS-FibrosisPathologies.isa.json) | ISA-JSON of the NCATS-FibrosisPathologies investigation. |
| [isa-json/Stanford-CardiacOrganoids.isa.json](isa-json/Stanford-CardiacOrganoids.isa.json) | ISA-JSON of the Stanford-CardiacOrganoids investigation. |
| [isa-json/TAMU-ChemicalToxicology.isa.json](isa-json/TAMU-ChemicalToxicology.isa.json) | ISA-JSON of the TAMU-ChemicalToxicology investigation. |
| `isa-namo-view/` | The records read as ISA, with a proposed NAMO class for each row. |
| [isa-namo-view/COUNTS.json](isa-namo-view/COUNTS.json) | The figures of the view. |
| [isa-namo-view/INFORMATION_GAPS.json](isa-namo-view/INFORMATION_GAPS.json) | Per NAMO class, the fields NAMO expects that the landscape does not state. |
| [isa-namo-view/INPUTS.json](isa-namo-view/INPUTS.json) | The files the view was read from, with checksums. |
| [isa-namo-view/ISA_NAMO_VIEW.html](isa-namo-view/ISA_NAMO_VIEW.html) | The view explained (web page). |
| [isa-namo-view/ISA_NAMO_VIEW.json](isa-namo-view/ISA_NAMO_VIEW.json) | One entry per current landscape row: where it sits in ISA and the NAMO class proposed for it, with the text that cued it. |
| [isa-namo-view/ISA_NAMO_VIEW.md](isa-namo-view/ISA_NAMO_VIEW.md) | The view explained (Markdown). |
| [isa-namo-view/MAPPING_GAPS.json](isa-namo-view/MAPPING_GAPS.json) | Where ISA, NAMHub and NAMO do not line up, by kind of gap. |
| [isa-namo-view/NAMO_CLASSIFICATIONS.yaml](isa-namo-view/NAMO_CLASSIFICATIONS.yaml) | Per NAM study, the NAMO classes proposed for its rows. |
| `manifest/` | The NAMs Fusion Pipeline Manifest, the full documentation. |
| [manifest/NFP-MVP1-MANIFEST.html](manifest/NFP-MVP1-MANIFEST.html) | The NAMs Fusion Pipeline Manifest with its addendum of November 9, the full documentation of this package; it ends with Appendix N, a package index and dependency diagram. |
| `model/` | NAMHub LinkML v2.0 and the core model it rests on, whole, as in the repository. |
| `model/namhub_v2/` | NAMHub modules. |
| `model/namhub_v2/adr/` | Architecture decision records. |
| [model/namhub_v2/adr/ADR-001-separate-compile.md](model/namhub_v2/adr/ADR-001-separate-compile.md) | Architecture decision record 001: separate compile. |
| [model/namhub_v2/adr/ADR-002-frozen-namo-prefix.md](model/namhub_v2/adr/ADR-002-frozen-namo-prefix.md) | Architecture decision record 002: frozen namo prefix. |
| [model/namhub_v2/adr/ADR-003-dataset-non-equivalence.md](model/namhub_v2/adr/ADR-003-dataset-non-equivalence.md) | Architecture decision record 003: dataset non equivalence. |
| [model/namhub_v2/adr/ADR-004-modelsystem-non-equivalence.md](model/namhub_v2/adr/ADR-004-modelsystem-non-equivalence.md) | Architecture decision record 004: modelsystem non equivalence. |
| [model/namhub_v2/adr/ADR-005-in-chemico-is-namhub-own.md](model/namhub_v2/adr/ADR-005-in-chemico-is-namhub-own.md) | Architecture decision record 005: in chemico is namhub own. |
| [model/namhub_v2/adr/ADR-006-namobinding-superseded.md](model/namhub_v2/adr/ADR-006-namobinding-superseded.md) | Architecture decision record 006: namobinding superseded. |
| [model/namhub_v2/adr/ADR-007-isa-rules-against-the-integration-package.md](model/namhub_v2/adr/ADR-007-isa-rules-against-the-integration-package.md) | Architecture decision record 007: isa rules against the integration package. |
| [model/namhub_v2/adr/ADR-008-v2-subclasses-beside-frozen-classes.md](model/namhub_v2/adr/ADR-008-v2-subclasses-beside-frozen-classes.md) | Architecture decision record 008: v2 subclasses beside frozen classes. |
| [model/namhub_v2/adr/ADR-009-validator-limits-and-the-check-verb.md](model/namhub_v2/adr/ADR-009-validator-limits-and-the-check-verb.md) | Architecture decision record 009: validator limits and the check verb. |
| [model/namhub_v2/adr/ADR-010-the-namo-layer.md](model/namhub_v2/adr/ADR-010-the-namo-layer.md) | Architecture decision record 010: the namo layer. |
| `model/namhub_v2/application_profile/` | The NAMHub LinkML Application Profile. |
| [model/namhub_v2/application_profile/APPLICATION_PROFILE.yaml](model/namhub_v2/application_profile/APPLICATION_PROFILE.yaml) | The NAMHub LinkML Application Profile V2.0, the catalogue of its comments. |
| `model/namhub_v2/inventory/` | Inventory of the earlier model and records. |
| [model/namhub_v2/inventory/FINDINGS.json](model/namhub_v2/inventory/FINDINGS.json) | Findings of the inventory of the earlier model and records. |
| [model/namhub_v2/inventory/IDENTITY_AUDIT.json](model/namhub_v2/inventory/IDENTITY_AUDIT.json) | Audit of record identities in the earlier records. |
| [model/namhub_v2/inventory/SOURCE_MANIFEST.json](model/namhub_v2/inventory/SOURCE_MANIFEST.json) | The inputs of the inventory, with checksums. |
| `model/namhub_v2/landscape_release/` | Which survey files make up the release, and their history. |
| [model/namhub_v2/landscape_release/CURRENT.json](model/namhub_v2/landscape_release/CURRENT.json) | Which survey file version is current for each TDC. |
| [model/namhub_v2/landscape_release/FINDINGS.json](model/namhub_v2/landscape_release/FINDINGS.json) | Findings on the survey files of the release. |
| [model/namhub_v2/landscape_release/LINEAGE.json](model/namhub_v2/landscape_release/LINEAGE.json) | Lineage of each survey file across versions. |
| [model/namhub_v2/landscape_release/SOURCES.json](model/namhub_v2/landscape_release/SOURCES.json) | The survey files of the release, with checksums and Synapse versions. |
| [model/namhub_v2/landscape_release/VERSION_HISTORY.json](model/namhub_v2/landscape_release/VERSION_HISTORY.json) | Version history of each survey file. |
| `model/namhub_v2/mappings/` | NAMHub to NAMO mappings. |
| [model/namhub_v2/mappings/namo_mappings.yaml](model/namhub_v2/mappings/namo_mappings.yaml) | Registry of NAMHub to NAMO mappings. |
| [model/namhub_v2/namhub.yaml](model/namhub_v2/namhub.yaml) | Entry of NAMHub LinkML v2.0; it imports the NAMHub and core modules, not the descriptors module. |
| [model/namhub_v2/namhub_descriptors.yaml](model/namhub_v2/namhub_descriptors.yaml) | Role-distinct descriptors module. |
| [model/namhub_v2/namhub_descriptors_entry.yaml](model/namhub_v2/namhub_descriptors_entry.yaml) | Entry that reads NAMHub LinkML v2.0 together with the descriptors module. |
| [model/namhub_v2/namhub_isa_v2.yaml](model/namhub_v2/namhub_isa_v2.yaml) | ISA rules: an Investigation per TDC, every NAM a Study, assays and datasets from what the TDC declared. |
| [model/namhub_v2/namhub_model_records.yaml](model/namhub_v2/namhub_model_records.yaml) | Persistent model references: model records, versions, classifications and bindings. |
| [model/namhub_v2/namhub_namo_bridge.yaml](model/namhub_v2/namhub_namo_bridge.yaml) | Bridge from NAMHub classes and slots to NAMO. |
| [model/namhub_v2/namhub_namo_layer.yaml](model/namhub_v2/namhub_namo_layer.yaml) | NAMO classes, slots and value lists as NAMHub uses them. |
| `model/namhub_v2/namo_corrected/` | NAMO with its schema defect corrected. |
| [model/namhub_v2/namo_corrected/PATCHES.json](model/namhub_v2/namo_corrected/PATCHES.json) | The corrections applied to the pinned NAMO schema, each with its reason. |
| [model/namhub_v2/namo_corrected/UPSTREAM_ISSUE.md](model/namhub_v2/namo_corrected/UPSTREAM_ISSUE.md) | The issue reported to NAMO for the corrected schema defect. |
| [model/namhub_v2/namo_corrected/namo.owl.ttl](model/namhub_v2/namo_corrected/namo.owl.ttl) | Corrected NAMO as OWL. |
| [model/namhub_v2/namo_corrected/namo.schema.json](model/namhub_v2/namo_corrected/namo.schema.json) | Corrected NAMO as JSON Schema. |
| [model/namhub_v2/namo_corrected/namo.yaml](model/namhub_v2/namo_corrected/namo.yaml) | Corrected NAMO LinkML schema. |
| `model/namhub_v2/namo_layer/` | Catalogue of the NAMO layer. |
| [model/namhub_v2/namo_layer/NAMO_LAYER_CATALOGUE.json](model/namhub_v2/namo_layer/NAMO_LAYER_CATALOGUE.json) | Catalogue of the NAMO classes, slots and value lists the NAMO layer carries. |
| `model/namhub_v2/namo_mapping/` | Rules that propose NAMO classes. |
| [model/namhub_v2/namo_mapping/RULES.yaml](model/namhub_v2/namo_mapping/RULES.yaml) | Rule table that proposes a NAMO class from survey text. |
| `model/namhub_v2/sage_templates/` | Plan from which the templates are projected. |
| [model/namhub_v2/sage_templates/ASSAY_FAMILIES.json](model/namhub_v2/sage_templates/ASSAY_FAMILIES.json) | Which survey assays each assay data file template covers. |
| [model/namhub_v2/sage_templates/NEAR_DUPLICATE_VALUES.md](model/namhub_v2/sage_templates/NEAR_DUPLICATE_VALUES.md) | Sage value labels that differ only by case or punctuation. |
| [model/namhub_v2/sage_templates/TEMPLATE_PLAN.yaml](model/namhub_v2/sage_templates/TEMPLATE_PLAN.yaml) | Plan of the templates: each template's fields and their sources. |
| `model/namhub_v2/tdc_abstracts/` | TDC grant abstracts as records. |
| [model/namhub_v2/tdc_abstracts/CROSSWALK.json](model/namhub_v2/tdc_abstracts/CROSSWALK.json) | Crosswalk from TDC grant abstracts to TDC names. |
| [model/namhub_v2/tdc_abstracts/FINDINGS.json](model/namhub_v2/tdc_abstracts/FINDINGS.json) | Findings on the TDC abstracts workbook. |
| [model/namhub_v2/tdc_abstracts/TDC_ABSTRACTS.json](model/namhub_v2/tdc_abstracts/TDC_ABSTRACTS.json) | The TDC grant abstracts as records. |
| `model/ndhcc/` | Version 1 core modules the version 2 core imports. |
| [model/ndhcc/RELEASE_RECORD.yaml](model/ndhcc/RELEASE_RECORD.yaml) | Release record of the version 1 core: each file and its checksum. |
| `model/ndhcc/bindings/` | Ontology bindings of the core model's slots and values. |
| [model/ndhcc/bindings/KG_BINDING_REPORT.md](model/ndhcc/bindings/KG_BINDING_REPORT.md) | Report of the machine-proposed slot mappings and value-set bindings. |
| [model/ndhcc/bindings/kg_label_snapshot.manifest.json](model/ndhcc/bindings/kg_label_snapshot.manifest.json) | Manifest of the ontology label snapshot the bindings were read against. |
| [model/ndhcc/bindings/ndhcc_kg_bindings.sssom.tsv](model/ndhcc/bindings/ndhcc_kg_bindings.sssom.tsv) | Slot and value bindings to ontology terms, in SSSOM. |
| [model/ndhcc/bindings/ndhcc_kg_proposals.json](model/ndhcc/bindings/ndhcc_kg_proposals.json) | Proposed ontology terms per value, with confidence. |
| [model/ndhcc/bindings/routing.json](model/ndhcc/bindings/routing.json) | Which ontology each model element is bound to. |
| [model/ndhcc/credibility.yaml](model/ndhcc/credibility.yaml) | Model credibility classes. |
| [model/ndhcc/evidence.yaml](model/ndhcc/evidence.yaml) | Evidence and claims classes. |
| [model/ndhcc/landscape_value_map.yaml](model/ndhcc/landscape_value_map.yaml) | Resolution table from survey values to ontology terms. |
| [model/ndhcc/ndhcc.yaml](model/ndhcc/ndhcc.yaml) | Version 1 core entry, imported by the version 2 core. |
| [model/ndhcc/ndhcc_core.yaml](model/ndhcc/ndhcc_core.yaml) | Core classes, slots and value lists shared by every module. |
| [model/ndhcc/ndhcc_cou.yaml](model/ndhcc/ndhcc_cou.yaml) | Context of Use and landscape survey classes. |
| [model/ndhcc/ndhcc_isa.yaml](model/ndhcc/ndhcc_isa.yaml) | ISA backbone: Investigation, Study, Assay, Dataset and the consortium's extensions. |
| [model/ndhcc/ndhcc_qc.yaml](model/ndhcc/ndhcc_qc.yaml) | Quality-control module, granular. |
| [model/ndhcc/origin_shapes.ttl](model/ndhcc/origin_shapes.ttl) | SHACL shapes for the origin rules over an RDF projection of the records. |
| [model/ndhcc/projection.yaml](model/ndhcc/projection.yaml) | Projection profile classes: how the model is projected into other shapes. |
| [model/ndhcc/quality.yaml](model/ndhcc/quality.yaml) | Quality assessment classes. |
| [model/ndhcc/release.yaml](model/ndhcc/release.yaml) | Release classes. |
| [model/ndhcc/sage_machinery.yaml](model/ndhcc/sage_machinery.yaml) | Classes describing the acts of Sage's CURATOR machinery. |
| `model/ndhcc_v2/` | Version 2 core modules NAMHub rests on. |
| [model/ndhcc_v2/RELEASE_RECORD.yaml](model/ndhcc_v2/RELEASE_RECORD.yaml) | Release record of the version 2 quality-control and Context of Use modules. |
| [model/ndhcc_v2/RELEASE_RECORD_projection_v2.yaml](model/ndhcc_v2/RELEASE_RECORD_projection_v2.yaml) | Release record of the version 2 projection module. |
| [model/ndhcc_v2/ndhcc_cou_v2.yaml](model/ndhcc_v2/ndhcc_cou_v2.yaml) | Context of Use frameworks, governance and traceability. |
| [model/ndhcc_v2/ndhcc_projection_v2.yaml](model/ndhcc_v2/ndhcc_projection_v2.yaml) | Version 2 projection module (not imported by NAMHub LinkML v2.0). |
| [model/ndhcc_v2/ndhcc_qc_v2.yaml](model/ndhcc_v2/ndhcc_qc_v2.yaml) | Quality-control frameworks, result shapes and applicability. |
| [model/ndhcc_v2/ndhcc_v2.yaml](model/ndhcc_v2/ndhcc_v2.yaml) | Version 2 core entry that NAMHub LinkML v2.0 rests on. |
| `records/` | The landscape as NAMHub LinkML v2.0 records (the master). |
| [records/CONTINUITY.json](records/CONTINUITY.json) | How each record relates to the previous release: continued, rekeyed, superseded or with no successor. |
| [records/COUNTS.json](records/COUNTS.json) | The figures of the records. |
| [records/FINDINGS.json](records/FINDINGS.json) | What the reading of the survey noticed: spelling crosswalks, information gaps, refused rows, source facts. |
| [records/INPUTS.json](records/INPUTS.json) | The files the records were read from, with checksums. |
| [records/NAMHUB_RELEASE.yaml](records/NAMHUB_RELEASE.yaml) | The v2 records, the master: investigations, NAM studies, assays, datasets and the survey files they were read from. |
| `sources/` | The sources everything else is read from. |
| `sources/landscape-2026-11-08/` | The data landscape survey files of the release, as downloaded from Synapse. |
| [sources/landscape-2026-11-08/104943507_push_data6230031045519666870.csv](sources/landscape-2026-11-08/104943507_push_data6230031045519666870.csv) | Survey file as downloaded from Synapse. |
| [sources/landscape-2026-11-08/108558000_push_data3538764692067970742.csv](sources/landscape-2026-11-08/108558000_push_data3538764692067970742.csv) | Survey file as downloaded from Synapse. |
| [sources/landscape-2026-11-08/113700849_push_data1510086858631699801.csv](sources/landscape-2026-11-08/113700849_push_data1510086858631699801.csv) | Survey file as downloaded from Synapse. |
| [sources/landscape-2026-11-08/115748145_push_data2412730577936776254.csv](sources/landscape-2026-11-08/115748145_push_data2412730577936776254.csv) | Survey file as downloaded from Synapse. |
| [sources/landscape-2026-11-08/119697450_push_data7447306111835574672.csv](sources/landscape-2026-11-08/119697450_push_data7447306111835574672.csv) | Survey file as downloaded from Synapse. |
| [sources/landscape-2026-11-08/119950116_push_data1280733897573700794.csv](sources/landscape-2026-11-08/119950116_push_data1280733897573700794.csv) | Survey file as downloaded from Synapse. |
| [sources/landscape-2026-11-08/120205530_push_data6799449111995216587.csv](sources/landscape-2026-11-08/120205530_push_data6799449111995216587.csv) | Survey file as downloaded from Synapse. |
| [sources/landscape-2026-11-08/96488546_push_data12752989248743415391.csv](sources/landscape-2026-11-08/96488546_push_data12752989248743415391.csv) | Survey file as downloaded from Synapse. |
| [sources/landscape-2026-11-08/97091843_push_data11648957121327967817.csv](sources/landscape-2026-11-08/97091843_push_data11648957121327967817.csv) | Survey file as downloaded from Synapse. |
| [sources/landscape-2026-11-08/Job-950384439298347245596194048.csv](sources/landscape-2026-11-08/Job-950384439298347245596194048.csv) | Survey file as downloaded from Synapse. |
| [sources/landscape-2026-11-08/Job-9503861912268750558379077882.csv](sources/landscape-2026-11-08/Job-9503861912268750558379077882.csv) | Survey file as downloaded from Synapse. |
| [sources/landscape-2026-11-08/cchmc_landscape_v3.csv](sources/landscape-2026-11-08/cchmc_landscape_v3.csv) | Survey file as downloaded from Synapse. |
| [sources/landscape-2026-11-08/manifest.csv](sources/landscape-2026-11-08/manifest.csv) | Synapse listing of the survey files: identifier, version, size and checksum. |
| `sources/namo-ec7a5fe/` | NAMO, the upstream ontology of NAM types, pinned at one upstream version. |
| [sources/namo-ec7a5fe/LICENSE](sources/namo-ec7a5fe/LICENSE) | Licence of NAMO. |
| [sources/namo-ec7a5fe/MANIFEST.txt](sources/namo-ec7a5fe/MANIFEST.txt) | Where and when the pinned NAMO was collected. |
| [sources/namo-ec7a5fe/SHA256SUMS.txt](sources/namo-ec7a5fe/SHA256SUMS.txt) | Checksums of the pinned NAMO files. |
| [sources/namo-ec7a5fe/namo.owl.ttl](sources/namo-ec7a5fe/namo.owl.ttl) | NAMO as OWL at the pinned upstream version. |
| [sources/namo-ec7a5fe/namo.shacl.ttl](sources/namo-ec7a5fe/namo.shacl.ttl) | NAMO as SHACL at the pinned upstream version. |
| [sources/namo-ec7a5fe/namo.yaml](sources/namo-ec7a5fe/namo.yaml) | NAMO LinkML schema at the pinned upstream version. |
| `sources/tdc-abstracts/` | The TDC grant abstracts workbook. |
| [sources/tdc-abstracts/TDC_Abstracts_NIH_Reporter.xlsx](sources/tdc-abstracts/TDC_Abstracts_NIH_Reporter.xlsx) | Workbook of TDC grant abstracts from NIH RePORTER. |
| `templates/` | Synapse templates, release 0.2.0. |
| [templates/CACHE_KEY.yaml](templates/CACHE_KEY.yaml) | The inputs the templates were generated from, each with its checksum. |
| [templates/CHANGELOG.md](templates/CHANGELOG.md) | What each templates release changed. |
| [templates/LOSS_REPORT.md](templates/LOSS_REPORT.md) | What the templates could not carry from the model, counted. |
| [templates/MANIFEST.sha256](templates/MANIFEST.sha256) | Checksums of every file of the templates release. |
| [templates/PROVENANCE_MATRIX.json](templates/PROVENANCE_MATRIX.json) | Where every template field and value comes from (data). |
| [templates/PROVENANCE_MATRIX.md](templates/PROVENANCE_MATRIX.md) | Where every template field and value comes from (readable). |
| [templates/REGISTRATION_MANIFEST.json](templates/REGISTRATION_MANIFEST.json) | The order in which to register the templates in Synapse, with each schema's checksum. |
| `templates/docs/` | Template documentation. |
| [templates/docs/AssayFileCellBasedScreen.md](templates/docs/AssayFileCellBasedScreen.md) | Field-by-field documentation of the AssayFileCellBasedScreen template. |
| [templates/docs/AssayFileClinicalData.md](templates/docs/AssayFileClinicalData.md) | Field-by-field documentation of the AssayFileClinicalData template. |
| [templates/docs/AssayFileDigitalPathology.md](templates/docs/AssayFileDigitalPathology.md) | Field-by-field documentation of the AssayFileDigitalPathology template. |
| [templates/docs/AssayFileElectrophysiology.md](templates/docs/AssayFileElectrophysiology.md) | Field-by-field documentation of the AssayFileElectrophysiology template. |
| [templates/docs/AssayFileFlowCytometry.md](templates/docs/AssayFileFlowCytometry.md) | Field-by-field documentation of the AssayFileFlowCytometry template. |
| [templates/docs/AssayFileImmunoMicroscopy.md](templates/docs/AssayFileImmunoMicroscopy.md) | Field-by-field documentation of the AssayFileImmunoMicroscopy template. |
| [templates/docs/AssayFileMassSpectrometry.md](templates/docs/AssayFileMassSpectrometry.md) | Field-by-field documentation of the AssayFileMassSpectrometry template. |
| [templates/docs/AssayFileMicroscopy.md](templates/docs/AssayFileMicroscopy.md) | Field-by-field documentation of the AssayFileMicroscopy template. |
| [templates/docs/AssayFileOtherSequencing.md](templates/docs/AssayFileOtherSequencing.md) | Field-by-field documentation of the AssayFileOtherSequencing template. |
| [templates/docs/AssayFileRNASeq.md](templates/docs/AssayFileRNASeq.md) | Field-by-field documentation of the AssayFileRNASeq template. |
| [templates/docs/AssayFileSingleCellRNASeq.md](templates/docs/AssayFileSingleCellRNASeq.md) | Field-by-field documentation of the AssayFileSingleCellRNASeq template. |
| [templates/docs/AssayFileSingleNucleusATACSeq.md](templates/docs/AssayFileSingleNucleusATACSeq.md) | Field-by-field documentation of the AssayFileSingleNucleusATACSeq template. |
| [templates/docs/AssayFileSingleNucleusRNASeq.md](templates/docs/AssayFileSingleNucleusRNASeq.md) | Field-by-field documentation of the AssayFileSingleNucleusRNASeq template. |
| [templates/docs/AssayFileSpatialTranscriptomics.md](templates/docs/AssayFileSpatialTranscriptomics.md) | Field-by-field documentation of the AssayFileSpatialTranscriptomics template. |
| [templates/docs/INDEX.md](templates/docs/INDEX.md) | Every component of the templates release against Sage's constructs in CURATOR and Synapse. |
| [templates/docs/NAMInSilicoModel.md](templates/docs/NAMInSilicoModel.md) | Field-by-field documentation of the NAMInSilicoModel template. |
| [templates/docs/NAMModelSystem.md](templates/docs/NAMModelSystem.md) | Field-by-field documentation of the NAMModelSystem template. |
| [templates/docs/NEAR_DUPLICATE_VALUES.md](templates/docs/NEAR_DUPLICATE_VALUES.md) | Sage value labels that differ only by case or punctuation, kept as Sage writes them. |
| [templates/docs/NEXT_RELEASE.md](templates/docs/NEXT_RELEASE.md) | What the next templates release (0.3.0) carries. |
| [templates/docs/index.html](templates/docs/index.html) | The template documentation; start here. |
| `templates/examples/` | One example record per template, with where each value came from. |
| [templates/examples/AssayFileCellBasedScreen.example.json](templates/examples/AssayFileCellBasedScreen.example.json) | An example AssayFileCellBasedScreen record filled from a landscape row. |
| [templates/examples/AssayFileCellBasedScreen.example.provenance.json](templates/examples/AssayFileCellBasedScreen.example.provenance.json) | Where each value of the AssayFileCellBasedScreen example came from. |
| [templates/examples/AssayFileClinicalData.example.json](templates/examples/AssayFileClinicalData.example.json) | An example AssayFileClinicalData record filled from a landscape row. |
| [templates/examples/AssayFileClinicalData.example.provenance.json](templates/examples/AssayFileClinicalData.example.provenance.json) | Where each value of the AssayFileClinicalData example came from. |
| [templates/examples/AssayFileDigitalPathology.example.json](templates/examples/AssayFileDigitalPathology.example.json) | An example AssayFileDigitalPathology record filled from a landscape row. |
| [templates/examples/AssayFileDigitalPathology.example.provenance.json](templates/examples/AssayFileDigitalPathology.example.provenance.json) | Where each value of the AssayFileDigitalPathology example came from. |
| [templates/examples/AssayFileElectrophysiology.example.json](templates/examples/AssayFileElectrophysiology.example.json) | An example AssayFileElectrophysiology record filled from a landscape row. |
| [templates/examples/AssayFileElectrophysiology.example.provenance.json](templates/examples/AssayFileElectrophysiology.example.provenance.json) | Where each value of the AssayFileElectrophysiology example came from. |
| [templates/examples/AssayFileFlowCytometry.example.json](templates/examples/AssayFileFlowCytometry.example.json) | An example AssayFileFlowCytometry record filled from a landscape row. |
| [templates/examples/AssayFileFlowCytometry.example.provenance.json](templates/examples/AssayFileFlowCytometry.example.provenance.json) | Where each value of the AssayFileFlowCytometry example came from. |
| [templates/examples/AssayFileImmunoMicroscopy.example.json](templates/examples/AssayFileImmunoMicroscopy.example.json) | An example AssayFileImmunoMicroscopy record filled from a landscape row. |
| [templates/examples/AssayFileImmunoMicroscopy.example.provenance.json](templates/examples/AssayFileImmunoMicroscopy.example.provenance.json) | Where each value of the AssayFileImmunoMicroscopy example came from. |
| [templates/examples/AssayFileMassSpectrometry.example.json](templates/examples/AssayFileMassSpectrometry.example.json) | An example AssayFileMassSpectrometry record filled from a landscape row. |
| [templates/examples/AssayFileMassSpectrometry.example.provenance.json](templates/examples/AssayFileMassSpectrometry.example.provenance.json) | Where each value of the AssayFileMassSpectrometry example came from. |
| [templates/examples/AssayFileMicroscopy.example.json](templates/examples/AssayFileMicroscopy.example.json) | An example AssayFileMicroscopy record filled from a landscape row. |
| [templates/examples/AssayFileMicroscopy.example.provenance.json](templates/examples/AssayFileMicroscopy.example.provenance.json) | Where each value of the AssayFileMicroscopy example came from. |
| [templates/examples/AssayFileOtherSequencing.example.json](templates/examples/AssayFileOtherSequencing.example.json) | An example AssayFileOtherSequencing record filled from a landscape row. |
| [templates/examples/AssayFileOtherSequencing.example.provenance.json](templates/examples/AssayFileOtherSequencing.example.provenance.json) | Where each value of the AssayFileOtherSequencing example came from. |
| [templates/examples/AssayFileRNASeq.example.json](templates/examples/AssayFileRNASeq.example.json) | An example AssayFileRNASeq record filled from a landscape row. |
| [templates/examples/AssayFileRNASeq.example.provenance.json](templates/examples/AssayFileRNASeq.example.provenance.json) | Where each value of the AssayFileRNASeq example came from. |
| [templates/examples/AssayFileSingleCellRNASeq.example.json](templates/examples/AssayFileSingleCellRNASeq.example.json) | An example AssayFileSingleCellRNASeq record filled from a landscape row. |
| [templates/examples/AssayFileSingleCellRNASeq.example.provenance.json](templates/examples/AssayFileSingleCellRNASeq.example.provenance.json) | Where each value of the AssayFileSingleCellRNASeq example came from. |
| [templates/examples/AssayFileSingleNucleusATACSeq.example.json](templates/examples/AssayFileSingleNucleusATACSeq.example.json) | An example AssayFileSingleNucleusATACSeq record filled from a landscape row. |
| [templates/examples/AssayFileSingleNucleusATACSeq.example.provenance.json](templates/examples/AssayFileSingleNucleusATACSeq.example.provenance.json) | Where each value of the AssayFileSingleNucleusATACSeq example came from. |
| [templates/examples/AssayFileSingleNucleusRNASeq.example.json](templates/examples/AssayFileSingleNucleusRNASeq.example.json) | An example AssayFileSingleNucleusRNASeq record filled from a landscape row. |
| [templates/examples/AssayFileSingleNucleusRNASeq.example.provenance.json](templates/examples/AssayFileSingleNucleusRNASeq.example.provenance.json) | Where each value of the AssayFileSingleNucleusRNASeq example came from. |
| [templates/examples/AssayFileSpatialTranscriptomics.example.json](templates/examples/AssayFileSpatialTranscriptomics.example.json) | An example AssayFileSpatialTranscriptomics record filled from a landscape row. |
| [templates/examples/AssayFileSpatialTranscriptomics.example.provenance.json](templates/examples/AssayFileSpatialTranscriptomics.example.provenance.json) | Where each value of the AssayFileSpatialTranscriptomics example came from. |
| [templates/examples/NAMInSilicoModel.example.json](templates/examples/NAMInSilicoModel.example.json) | An example NAMInSilicoModel record filled from a landscape row. |
| [templates/examples/NAMInSilicoModel.example.provenance.json](templates/examples/NAMInSilicoModel.example.provenance.json) | Where each value of the NAMInSilicoModel example came from. |
| [templates/examples/NAMModelSystem.example.json](templates/examples/NAMModelSystem.example.json) | An example NAMModelSystem record filled from a landscape row. |
| [templates/examples/NAMModelSystem.example.provenance.json](templates/examples/NAMModelSystem.example.provenance.json) | Where each value of the NAMModelSystem example came from. |
| `templates/isa-namo-view/` | Copy of the ISA-to-NAMO view as shipped with the templates. |
| [templates/isa-namo-view/INFORMATION_GAPS.json](templates/isa-namo-view/INFORMATION_GAPS.json) | Copy shipped with the templates. Per NAMO class, the fields NAMO expects that the landscape does not state. |
| [templates/isa-namo-view/ISA_NAMO_VIEW.html](templates/isa-namo-view/ISA_NAMO_VIEW.html) | Copy shipped with the templates. The view explained (web page). |
| [templates/isa-namo-view/ISA_NAMO_VIEW.json](templates/isa-namo-view/ISA_NAMO_VIEW.json) | Copy shipped with the templates. One entry per current landscape row: where it sits in ISA and the NAMO class proposed for it, with the text that cued it. |
| [templates/isa-namo-view/ISA_NAMO_VIEW.md](templates/isa-namo-view/ISA_NAMO_VIEW.md) | Copy shipped with the templates. The view explained (Markdown). |
| [templates/isa-namo-view/MAPPING_GAPS.json](templates/isa-namo-view/MAPPING_GAPS.json) | Copy shipped with the templates. Where ISA, NAMHub and NAMO do not line up, by kind of gap. |
| [templates/isa-namo-view/NAMO_CLASSIFICATIONS.yaml](templates/isa-namo-view/NAMO_CLASSIFICATIONS.yaml) | Copy shipped with the templates. Per NAM study, the NAMO classes proposed for its rows. |
| `templates/mappings/` | Field and value mappings of each template and of each portal table. |
| [templates/mappings/AssayFileCellBasedScreen.mapping.jsonld](templates/mappings/AssayFileCellBasedScreen.mapping.jsonld) | Mapping of each AssayFileCellBasedScreen field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/AssayFileClinicalData.mapping.jsonld](templates/mappings/AssayFileClinicalData.mapping.jsonld) | Mapping of each AssayFileClinicalData field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/AssayFileDigitalPathology.mapping.jsonld](templates/mappings/AssayFileDigitalPathology.mapping.jsonld) | Mapping of each AssayFileDigitalPathology field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/AssayFileElectrophysiology.mapping.jsonld](templates/mappings/AssayFileElectrophysiology.mapping.jsonld) | Mapping of each AssayFileElectrophysiology field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/AssayFileFlowCytometry.mapping.jsonld](templates/mappings/AssayFileFlowCytometry.mapping.jsonld) | Mapping of each AssayFileFlowCytometry field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/AssayFileImmunoMicroscopy.mapping.jsonld](templates/mappings/AssayFileImmunoMicroscopy.mapping.jsonld) | Mapping of each AssayFileImmunoMicroscopy field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/AssayFileMassSpectrometry.mapping.jsonld](templates/mappings/AssayFileMassSpectrometry.mapping.jsonld) | Mapping of each AssayFileMassSpectrometry field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/AssayFileMicroscopy.mapping.jsonld](templates/mappings/AssayFileMicroscopy.mapping.jsonld) | Mapping of each AssayFileMicroscopy field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/AssayFileOtherSequencing.mapping.jsonld](templates/mappings/AssayFileOtherSequencing.mapping.jsonld) | Mapping of each AssayFileOtherSequencing field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/AssayFileRNASeq.mapping.jsonld](templates/mappings/AssayFileRNASeq.mapping.jsonld) | Mapping of each AssayFileRNASeq field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/AssayFileSingleCellRNASeq.mapping.jsonld](templates/mappings/AssayFileSingleCellRNASeq.mapping.jsonld) | Mapping of each AssayFileSingleCellRNASeq field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/AssayFileSingleNucleusATACSeq.mapping.jsonld](templates/mappings/AssayFileSingleNucleusATACSeq.mapping.jsonld) | Mapping of each AssayFileSingleNucleusATACSeq field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/AssayFileSingleNucleusRNASeq.mapping.jsonld](templates/mappings/AssayFileSingleNucleusRNASeq.mapping.jsonld) | Mapping of each AssayFileSingleNucleusRNASeq field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/AssayFileSpatialTranscriptomics.mapping.jsonld](templates/mappings/AssayFileSpatialTranscriptomics.mapping.jsonld) | Mapping of each AssayFileSpatialTranscriptomics field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/NAMInSilicoModel.mapping.jsonld](templates/mappings/NAMInSilicoModel.mapping.jsonld) | Mapping of each NAMInSilicoModel field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/NAMModelSystem.mapping.jsonld](templates/mappings/NAMModelSystem.mapping.jsonld) | Mapping of each NAMModelSystem field and value to NAMHub LinkML v2.0 and to Sage's names. |
| [templates/mappings/PortalDatasets.mapping.jsonld](templates/mappings/PortalDatasets.mapping.jsonld) | Mapping of Sage's portal table Datasets to NAMHub fields. |
| [templates/mappings/PortalGrants.mapping.jsonld](templates/mappings/PortalGrants.mapping.jsonld) | Mapping of Sage's portal table Grants to NAMHub fields. |
| [templates/mappings/PortalLandscape.mapping.jsonld](templates/mappings/PortalLandscape.mapping.jsonld) | Mapping of Sage's portal table Landscape to NAMHub fields. |
| [templates/mappings/PortalNAMs.mapping.jsonld](templates/mappings/PortalNAMs.mapping.jsonld) | Mapping of Sage's portal table NAMs to NAMHub fields. |
| [templates/mappings/PortalPeople.mapping.jsonld](templates/mappings/PortalPeople.mapping.jsonld) | Mapping of Sage's portal table People to NAMHub fields. |
| [templates/mappings/PortalPublications.mapping.jsonld](templates/mappings/PortalPublications.mapping.jsonld) | Mapping of Sage's portal table Publications to NAMHub fields. |
| [templates/mappings/PortalStudies.mapping.jsonld](templates/mappings/PortalStudies.mapping.jsonld) | Mapping of Sage's portal table Studies to NAMHub fields. |
| `templates/register/` | What Sage needs to register the templates. |
| [templates/register/README.md](templates/register/README.md) | How Sage registers the templates with its own Synapse account. |
| [templates/register/register_namhub_templates.py](templates/register/register_namhub_templates.py) | The registration script for Sage to run. |
| `templates/schemas/` | One Synapse JSON schema per template. |
| [templates/schemas/AssayFileCellBasedScreen.json](templates/schemas/AssayFileCellBasedScreen.json) | Synapse JSON schema of the AssayFileCellBasedScreen template. |
| [templates/schemas/AssayFileClinicalData.json](templates/schemas/AssayFileClinicalData.json) | Synapse JSON schema of the AssayFileClinicalData template. |
| [templates/schemas/AssayFileDigitalPathology.json](templates/schemas/AssayFileDigitalPathology.json) | Synapse JSON schema of the AssayFileDigitalPathology template. |
| [templates/schemas/AssayFileElectrophysiology.json](templates/schemas/AssayFileElectrophysiology.json) | Synapse JSON schema of the AssayFileElectrophysiology template. |
| [templates/schemas/AssayFileFlowCytometry.json](templates/schemas/AssayFileFlowCytometry.json) | Synapse JSON schema of the AssayFileFlowCytometry template. |
| [templates/schemas/AssayFileImmunoMicroscopy.json](templates/schemas/AssayFileImmunoMicroscopy.json) | Synapse JSON schema of the AssayFileImmunoMicroscopy template. |
| [templates/schemas/AssayFileMassSpectrometry.json](templates/schemas/AssayFileMassSpectrometry.json) | Synapse JSON schema of the AssayFileMassSpectrometry template. |
| [templates/schemas/AssayFileMicroscopy.json](templates/schemas/AssayFileMicroscopy.json) | Synapse JSON schema of the AssayFileMicroscopy template. |
| [templates/schemas/AssayFileOtherSequencing.json](templates/schemas/AssayFileOtherSequencing.json) | Synapse JSON schema of the AssayFileOtherSequencing template. |
| [templates/schemas/AssayFileRNASeq.json](templates/schemas/AssayFileRNASeq.json) | Synapse JSON schema of the AssayFileRNASeq template. |
| [templates/schemas/AssayFileSingleCellRNASeq.json](templates/schemas/AssayFileSingleCellRNASeq.json) | Synapse JSON schema of the AssayFileSingleCellRNASeq template. |
| [templates/schemas/AssayFileSingleNucleusATACSeq.json](templates/schemas/AssayFileSingleNucleusATACSeq.json) | Synapse JSON schema of the AssayFileSingleNucleusATACSeq template. |
| [templates/schemas/AssayFileSingleNucleusRNASeq.json](templates/schemas/AssayFileSingleNucleusRNASeq.json) | Synapse JSON schema of the AssayFileSingleNucleusRNASeq template. |
| [templates/schemas/AssayFileSpatialTranscriptomics.json](templates/schemas/AssayFileSpatialTranscriptomics.json) | Synapse JSON schema of the AssayFileSpatialTranscriptomics template. |
| [templates/schemas/NAMInSilicoModel.json](templates/schemas/NAMInSilicoModel.json) | Synapse JSON schema of the NAMInSilicoModel template. |
| [templates/schemas/NAMModelSystem.json](templates/schemas/NAMModelSystem.json) | Synapse JSON schema of the NAMModelSystem template. |
