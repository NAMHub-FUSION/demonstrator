# ADR-003: NAMHub Dataset is not NAMO Dataset

Status: accepted for NAMHub LinkML v2.0 (2.0.0-dev). Measured 2026-11-08.

## Context

Both schemas define a class `Dataset`.

- NAMHub (`specs/ndhcc/ndhcc_isa.yaml` line 551, under NamedThing): the data output of an Assay,
  produced by exactly one Assay at one processing level, and the unit a submitter names, plans and
  delivers.
- NAMO (`specs/namhub_v2/namo_corrected/namo.yaml` line 193): a container with two attributes,
  `model_systems` (a list of ModelSystem) and `studies` (a list of Study). It has no
  description, no `is_a` and no data files.

A NAMO Dataset groups model records (for example all the NAM models of a laboratory or a program).
A NAMHub Dataset groups the data an assay run produced. The two share a name and no extension.

## Decision

The registry entry NM-009 maps NAMHub `Dataset` to nothing (`no_mapping`) and says why. The NAMO
class of the same name is deliberately not given as a target, not even as a related match.

## Consequences

- No inference, query or load may treat a NAMHub Dataset as a NAMO Dataset or the reverse.
- Where a NAMHub dataset and a NAMO container are to be related, the model-records unit does it with
  an explicit link between the two records, not through this registry.
- The shared class name is one of the five recorded collisions (ADR-001).

## Evidence

- NAMHub Dataset: `ndhcc_isa.yaml` line 551. NAMO Dataset: `namo.yaml` line 193 (two attributes).
- Registry entry NM-009, with a positive fixture (no_mapping admitted) and a negative fixture (an
  exact match to NAMO Dataset refused).
