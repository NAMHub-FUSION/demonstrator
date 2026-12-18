# Dynamic enum definitions sit under permissible_values in 9 enums of namo.yaml

Repository: monarch-initiative/namo. File: `src/namo/schema/namo.yaml`. Commit observed: `ec7a5fe9e322240eb10f94f5f801976ee914902c` (main).

## Summary

In 9 enums, the dynamic-enum keys `source_nodes`, `is_direct` and `relationship_types` are written directly under `permissible_values:`. LinkML reads every key under `permissible_values:` as a permissible value, so each of these keys becomes a literal value of the enum, and the enum does not define the ontology-based set it was written to define. 12 lines are affected: 1568, 1576, 1589, 1598, 1613, 1619, 1625, 1637, 1643, 1666, 1674, 1682.

The enums are: `SpeciesEnum`, `OrganEnum`, `AnatomicalStructureEnum`, `CellTypeEnum`, `LifeStageEnum`, `PhenotypeEnum`, `StudyDesignEnum`, `InvestigativeProtocolEnum`, `SampleProcessingEnum`.

## Where

| Line | Enum | Item | Text at the line |
|---|---|---|---|
| 1568 | SpeciesEnum | P-01 | `permissible_values:` |
| 1576 | OrganEnum | P-02 | `permissible_values:` |
| 1589 | AnatomicalStructureEnum | P-03 | `permissible_values:` |
| 1598 | CellTypeEnum | P-04 | `permissible_values:` |
| 1613 | LifeStageEnum | P-05 | `- permissible_values:` |
| 1619 | LifeStageEnum | P-06 | `- permissible_values:` |
| 1625 | LifeStageEnum | P-07 | `- permissible_values:` |
| 1637 | PhenotypeEnum | P-08 | `- permissible_values:` |
| 1643 | PhenotypeEnum | P-09 | `- permissible_values:` |
| 1666 | StudyDesignEnum | P-10 | `permissible_values:` |
| 1674 | InvestigativeProtocolEnum | P-11 | `permissible_values:` |
| 1682 | SampleProcessingEnum | P-12 | `permissible_values:` |

At each line the next line starts with `source_nodes:`, `is_direct:` or `relationship_types:`. Two enums (`LifeStageEnum`, `PhenotypeEnum`) use the `include:` form, where the line is a list item (`- permissible_values:`); the other seven enums carry the key directly.

## Cause

LinkML's dynamic enums are defined with `reachable_from:` (a ReachabilityQuery), which takes `source_nodes`, `is_direct` and `relationship_types`. The key `permissible_values:` was written where `reachable_from:` belongs.

## Effect

The OWL in the repository (`project/owl/namo.owl.ttl`) declares 21 OWL classes whose local names are `source_nodes`, `is_direct` and `relationship_types`, for example `https://w3id.org/monarch-initiative/namo/CellTypeEnum#source_nodes`, for the 7 enums that carry the key directly (3 classes each).

## Fix

Rename the key at each line listed above, and change nothing else:

```diff
-    permissible_values:
+    reachable_from:
       source_nodes:
         - CL:0000000
       is_direct: false
       relationship_types:
         - rdfs:subClassOf
```

For the `include:` items the line is `- permissible_values:` and becomes `- reachable_from:`; indentation and the dash stay.

## Checked

With the 12 renames applied and no other byte changed, linkml-runtime 1.9.5 SchemaView loads the schema (56 classes, 33 enums), `gen-owl` and `gen-json-schema` (linkml 1.9.4) exit 0, no permissible value is named `source_nodes`, `is_direct` or `relationship_types`, and the generated OWL has no class with those local names.

## Unrelated note

On the corrected schema `gen-owl` logs 31 `Ambiguous attribute` warnings for 15 attributes (for example `methodology`, `correlation_coefficient` and `p_value`). They are not part of this issue and are mentioned only so they are not mistaken for an effect of the change.
