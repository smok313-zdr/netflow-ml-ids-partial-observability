> **Terminology:** S0–S8 are controlled feature-availability profiles; S4 removes packet-characteristic fields. Experiments A, B, and C are the three training/inference strategies. Universal V3 is the final cross-scenario train/validation/test split, not a detector version. See the [main README glossary](../README.md#terminology-and-reading-guide) for definitions.
 
# Selected final results (Universal V3)

## Frozen split

| Partition | Records | Connected components |
|---|---:|---:|
| Train | 1,673,123 | 57,999 |
| Validation | 358,067 | 13,422 |
| Test | 359,085 | 13,788 |

## Validation-selected B-Best in S4

The validation-only selection chose zero imputation for S4 (threshold 0.060870). On the test set, B-Best yielded Macro-F1 0.815423, attack F1 0.641189, precision 0.830672, recall 0.522095, AP 0.642290 and FPR 0.003793. See `universal_v3/experiment_K106_B_best_audit/K106_B_best_test_metrics.csv`.

## C versus B-Best in S4

The 5,000-replication paired component bootstrap found a favourable, statistically significant AP difference for C versus B-Best in all four masking-seed comparisons. The C-minus-B-Best AP differences were 0.291250, 0.317145, 0.321240 and 0.303988. Attack recall was also favourable and statistically significant in all four seeds. See `universal_v3/experiment_K108_S4_final_bootstrap/K108_S4_Bbest_four_seed_consistency.csv` and `K108_S4_Bbest_bootstrap_results.csv`.

This does not establish a general C advantage over A. S4 AP comparisons of C against A do not show a statistically significant improvement across the four seeds. The K108 consistency table also does not establish a four-of-four robust advantage for Macro-F1, precision or FPR.

## Variability across C initializations

In S4, Experiment C's four-seed mean Macro-F1 was 0.924168 (SD 0.074931), AP was 0.950696 (SD 0.013601), and FPR was 0.012265 (SD 0.016313). The dispersion, especially in FPR and Macro-F1, should remain visible in interpretation. See `universal_v3/experiment_C_distribution_priority/K100_experiment_C_four_seed_summary.csv`.

All results come from the public NF-UNSW-NB15-v2 benchmark, not operational military network telemetry.
