# NAMHub v2.0 role-distinct descriptors, landscape release 2026-11-08

Preliminary. These descriptors are read from the plans each TDC submitted in the data landscape survey. Each one keeps a role apart from its counterpart: where a model's cells came from versus what it represents, a donor's diagnosis versus the disease a model represents, what is put into a model versus what an assay observes, what an assay measures versus the technology it uses, and a dataset's data type versus its file format. Every value is a plan, as every survey value is. A value is written only where a column or a phrase states it; a role nobody stated is missing, not guessed.

Population: 281 current landscape rows, 278 placed in the v2 records (3 not placed: NCATS-Toxicology-001, NCATS-Toxicology-002, NCATS-Toxicology-003); 36 NAM studies, 196 assays, 278 datasets.

Values written: 1135 (931 from controlled columns, 204 from text); exact 679, close 213, unresolved 243; planned 1135, observed 0.

## Origin versus modelled species

| Slot | What it means | On | Ontology (closure roots) | Records stating it | Missing | Values exact / close / unresolved | Distinct labels (exact / close / unresolved) |
|---|---|---|---|---|---|---|---|
| origin_species | The species the model's cells or tissue came from (for example "human iPSC-derived"). | NAM study (nam_study_descriptors) | NCBITaxon (NCBITaxon:1) | 11 of 36 | 25 | 0 / 11 / 0 | 1 (0 / 1 / 0) |
| modelled_species | The species whose biology the model represents (for example "models of the human musculoskeletal system"). | NAM study (nam_study_descriptors) | NCBITaxon (NCBITaxon:1) | 10 of 36 | 26 | 0 / 10 / 0 | 1 (0 / 1 / 0) |
| species | DatasetSpecies: the species the data is about, as submitted; the form does not say origin or modelled. | assay (assays) | NCBITaxon (NCBITaxon:1) | 191 of 196 | 5 | 190 / 0 / 1 | 3 (2 / 0 / 1) |

## Origin versus modelled anatomy

| Slot | What it means | On | Ontology (closure roots) | Records stating it | Missing | Values exact / close / unresolved | Distinct labels (exact / close / unresolved) |
|---|---|---|---|---|---|---|---|
| origin_anatomy | The anatomical site the source material was taken from (for example "liver biopsy donors"). | NAM study (nam_study_descriptors) | UBERON (UBERON:0001062) | 4 of 36 | 32 | 4 / 0 / 5 | 7 (3 / 0 / 4) |
| modelled_anatomy | The organ, tissue or structure the model represents (for example "tendon and ligament organoid"). | NAM study (nam_study_descriptors) | UBERON (UBERON:0010000) | 31 of 36 | 5 | 10 / 0 / 58 | 26 (4 / 0 / 22) |

## Diagnosis versus modelled disease

| Slot | What it means | On | Ontology (closure roots) | Records stating it | Missing | Values exact / close / unresolved | Distinct labels (exact / close / unresolved) |
|---|---|---|---|---|---|---|---|
| origin_diagnosis | The diagnosis of the patient or donor the material came from (for example "IBD patient biopsies"). | NAM study (nam_study_descriptors) | MONDO (MONDO:0000001) | 8 of 36 | 28 | 0 / 0 / 17 | 9 (0 / 0 / 9) |
| modelled_disease | The disease state the model represents (for example "to model endometriosis"). | NAM study (nam_study_descriptors) | MONDO (MONDO:0000001) | 15 of 36 | 21 | 2 / 0 / 26 | 15 (1 / 0 / 14) |
| modelled_phenotypes | The phenotypes the model is built to reproduce (for example "exhibits ductal pathology"). | NAM study (nam_study_descriptors) | HP, MP (HP:0000118 MP:0000001) | 2 of 36 | 34 | 0 / 0 / 2 | 2 (0 / 0 / 2) |

## Input versus observed composition

| Slot | What it means | On | Ontology (closure roots) | Records stating it | Missing | Values exact / close / unresolved | Distinct labels (exact / close / unresolved) |
|---|---|---|---|---|---|---|---|
| input_cell_types | The cell types put into the model (for example "synovial fibroblast co-culture"). | NAM study (nam_study_descriptors) | CL (CL:0000000) | 6 of 36 | 30 | 4 / 0 / 4 | 5 (1 / 0 / 4) |
| observed_cell_types | The cell types an assay reports on (for example "abundance of monocyte and fibroblast populations"). | assay (assay_descriptors) | CL (CL:0000000) | 11 of 196 | 185 | 8 / 0 / 12 | 7 (2 / 0 / 5) |
| input_chemical_entities | The chemicals an assay exposes the model to (for example "exposed to lead, mercury"). | assay (assay_descriptors) | ChEBI (CHEBI:24431) | 5 of 196 | 191 | 0 / 0 / 17 | 7 (0 / 0 / 7) |
| observed_chemical_entities | The chemical analytes an assay measures (for example "urea secretion"). | assay (assay_descriptors) | ChEBI (CHEBI:24431) | 11 of 196 | 185 | 0 / 0 / 14 | 8 (0 / 0 / 8) |

## Measurement versus technology

| Slot | What it means | On | Ontology (closure roots) | Records stating it | Missing | Values exact / close / unresolved | Distinct labels (exact / close / unresolved) |
|---|---|---|---|---|---|---|---|
| measurement_type | What an assay measures (ISA measurement type). No landscape column states it. | assay (assays) | OBI, EFO (OBI:0000070 EFO:0000001) | 0 of 196 | 196 | 0 / 0 / 0 | 0 (0 / 0 / 0) |
| technology_type | The technology an assay uses (DatasetAssay). | assay (assays) | OBI, EFO (the value map also binds CHMO and NCIT) (OBI:0000070 EFO:0000001) | 196 of 196 | 0 | 110 / 63 / 23 | 38 (23 / 8 / 7) |

## Data type versus format

| Slot | What it means | On | Ontology (closure roots) | Records stating it | Missing | Values exact / close / unresolved | Distinct labels (exact / close / unresolved) |
|---|---|---|---|---|---|---|---|
| dataset_category | The kind of data (DatasetCategory). | dataset (datasets) | EDAM topic or data (the value map also binds NCIT and PATO) (edam:topic_0003 edam:data_0006) | 278 of 278 | 0 | 144 / 118 / 16 | 25 (11 / 12 / 2) |
| file_formats | How the data is serialised (DatasetFileFormat or DatasetFileFormats). | dataset (datasets) | EDAM format (edam:format_1915) | 256 of 278 | 22 | 207 / 11 / 48 | 27 (18 / 2 / 7) |

## Planned versus actual

Every value above carries planning_state planned: the landscape is a survey of plans. No value is observed, because no delivered data has been measured yet. Dates and counts already carry their own planning state in the model (upload_by_date, expected_number_of_files, expected_number_of_samples); they are not descriptors and are not restated here.

## By TDC (records stating each role)

| TDC | origin_species | modelled_species | species | origin_anatomy | modelled_anatomy | origin_diagnosis | modelled_disease | modelled_phenotypes | input_cell_types | observed_cell_types | input_chemical_entities | observed_chemical_entities | measurement_type | technology_type | dataset_category | file_formats |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BWH-Musculoskeletal | 7 | 10 | 43 | 0 | 10 | 1 | 1 | 0 | 1 | 0 | 4 | 0 | 0 | 43 | 53 | 49 |
| CCHMC-GIDiseases | 0 | 0 | 51 | 2 | 2 | 4 | 5 | 2 | 0 | 5 | 1 | 1 | 0 | 55 | 94 | 84 |
| JHU-OrganoidIntelligence | 0 | 0 | 8 | 0 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 8 | 8 |
| MIT-WomensHealth | 1 | 0 | 48 | 1 | 1 | 1 | 1 | 0 | 1 | 6 | 0 | 10 | 0 | 49 | 82 | 74 |
| NCATS-FibrosisPathologies | 1 | 0 | 12 | 1 | 7 | 2 | 6 | 0 | 4 | 0 | 0 | 0 | 0 | 12 | 12 | 12 |
| Stanford-CardiacOrganoids | 2 | 0 | 13 | 0 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 13 | 13 |
| TAMU-ChemicalToxicology | 0 | 0 | 16 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 16 | 16 |

## Unresolved labels

Labels kept as stated, with no ontology term bound. Most are adjectives or abbreviations (cardiac, MSK, IBD) whose term needs a curator, or terms the offline label sources (the landscape value map and the KG binding proposals) do not carry.

| Slot | Label (records) |
|---|---|
| species | Unknown (1) |
| origin_anatomy | intestinal (2), endometrial (1), pancreatic (1), small bowel (1) |
| modelled_anatomy | Musculoskeletal System (10), brain (6), ligament (3), MSK (3), tendon (3), Brain (2), cartilage (2), intestinal (2), muscle (2), musculoskeletal (2), pancreatic (2), Skeletal Muscle (2), Articular Cartilage (1), articular cartilage (1), Cardiac (1), cardiac (1), endometrial (1), gut (1), hepatic (1), Intervertebral Disc (1), IVD (1), Ligament (1), Muscle (1), Musculoskeletal (1), Myotendinous Unit (1), renal (1), renal proximal tubule (1), skeletal muscle (1), skin (1), Skin (1), Tendon (1) |
| origin_diagnosis | IBD (4), MASLD (3), HPSPF (2), MASH (2), acute recurrent pancreatitis (1), chronic pancreatitis (1), endometriosis (1), pancreatitis (1), Pancreatitis (1), RA (1) |
| modelled_disease | MASLD (4), IBD (3), fibrosis (2), MASH (2), pancreatitis (2), RA (2), adenomyosis (1), cardiovascular disease (1), endometriosis (1), Hermansky-Pudlak Syndrome Pulmonary Fibrosis (1), Hermansky-Pudlak syndrome pulmonary fibrosis (1), Pancreatitis (1), Preeclampsia (1), pulmonary fibrosis (1), Rheumatoid Arthritis (1), Scleroderma (1), scleroderma (1) |
| modelled_phenotypes | ductal pathology (1), MASLD disease activity phenotypes (1) |
| input_cell_types | endothelia (1), hepatocytes (1), stellate cells (1), Synovial Fibroblast (1) |
| observed_cell_types | epithelial (3), mesenchymal (3), intestinal epithelial (2), macrophage (2), monocyte (2) |
| input_chemical_entities | bisphenol A (3), carbon-based nanomaterials (3), lead (3), mercury (3), nickel (3), arsenic (1), LPS (1) |
| observed_chemical_entities | cytokine (3), prolactin (3), hormone (2), Steroid hormone (2), albumin (1), glutamine (1), IL6 (1), urea (1) |
| technology_type | single-nucleus ATAC-seq (6), whole exome sequencing (6), brightfield microscopy (3), electron microscopy (3), Unknown (3), calcium imaging (1), second harmonic generation imaging (1) |
| dataset_category | genomic variants (15), Characteristic (1) |
| file_formats | Github Repo (13), h5ad (13), fcs (9), docker image (7), Dockerimage (3), Jupyter notebook (2), rmd (1) |

## How to read a value

DESCRIPTORS.yaml has two parts. Under assays and datasets, each v2 Assay or Dataset that states one carries its existing role slots (technology_type and species; dataset_category and file_formats) as controlled values with the file, row and column that state them; their match is read from the value: maps_to an external term is exact, close_to or broader only is close, anything else is unresolved. Under nam_study_descriptors and assay_descriptors, each record names the NAM study or assay it describes and holds the added roles; each value there keeps its controlled value, its match, its planning state, the reading rule, the text span it came from (whitespace collapsed), and every file, row and column that states it.
