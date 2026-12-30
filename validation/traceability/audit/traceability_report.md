# Scientific Traceability Audit Report

- Tool: `ocpe-traceability-audit` v1.0.0
- Generated at: deterministic (suppressed)
- Git SHA: unknown
- OCPE commit: unknown
- Schema validation: ran
- **Status: PASS** (0 errors, 0 warnings, 0 infos)

## Registries

| Registry | Path | Entries | Load errors |
| --- | --- | ---: | ---: |
| references | literature/references.yaml | 83 | 0 |
| evidence | literature/evidence_registry.yaml | 49 | 0 |
| mechanisms | literature/mechanism_registry.yaml | 30 | 0 |
| equations | literature/equation_registry.yaml | 37 | 0 |
| parameters | literature/parameter_registry.yaml | 95 | 0 |
| validation_tests | validation/validation_registry.yaml | 31 | 0 |
| simulations | simulations/simulation_registry.yaml | 15 | 0 |

## Completeness

| Registry | Metric | Passed | Total | Rate |
| --- | --- | ---: | ---: | ---: |
| references | entries_with_id | 83 | 83 | 100.0% |
| evidence | entries_with_id | 49 | 49 | 100.0% |
| evidence | claims_with_references | 49 | 49 | 100.0% |
| mechanisms | entries_with_id | 30 | 30 | 100.0% |
| mechanisms | mechanisms_with_claims_or_exploratory | 30 | 30 | 100.0% |
| mechanisms | implemented_mechanisms_with_tests | 21 | 21 | 100.0% |
| equations | entries_with_id | 37 | 37 | 100.0% |
| equations | equations_with_expression | 37 | 37 | 100.0% |
| equations | equations_with_assumptions | 37 | 37 | 100.0% |
| equations | equations_with_provenance | 37 | 37 | 100.0% |
| equations | equations_fully_documented | 37 | 37 | 100.0% |
| parameters | entries_with_id | 95 | 95 | 100.0% |
| parameters | parameters_with_source | 95 | 95 | 100.0% |
| parameters | parameters_with_estimation_method | 95 | 95 | 100.0% |
| parameters | parameters_with_provenance | 95 | 95 | 100.0% |
| parameters | parameters_fully_documented | 95 | 95 | 100.0% |
| validation_tests | entries_with_id | 31 | 31 | 100.0% |
| validation_tests | tests_with_expected_behavior | 31 | 31 | 100.0% |
| validation_tests | tests_with_acceptance_criteria | 31 | 31 | 100.0% |
| validation_tests | tests_with_justification | 31 | 31 | 100.0% |
| validation_tests | tests_fully_specified | 31 | 31 | 100.0% |
| simulations | entries_with_id | 15 | 15 | 100.0% |
| simulations | simulations_with_config | 15 | 15 | 100.0% |
| simulations | simulations_with_model_provenance | 15 | 15 | 100.0% |

## Findings

No findings. Full traceability achieved.
