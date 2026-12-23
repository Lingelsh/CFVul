# CFVul: Function-level vulnerability detection via counterfactual ranking constraints

This archive contains aggregate results for the submission. Run `python3 results/check.py` from the extracted directory with Python 3.9 or newer. No package installation, downloads or model access are required.

## Reading the results

For each fix pair, the score of the vulnerable version is higher (correct), equal (tied) or lower (reversed) than the score of the fixed version. PairRank in percent is `100 × (correct + tied / 2) / pairs`. A matching alarm decision can conceal unequal scores. The script checks the row and column totals of the transition matrices against the counts for each run.

The main comparison uses the arithmetic mean and sample standard deviation of three separately calculated percentages. Each seed uses the same test pairs. For CodeBERT and the standardised CFVul output on PrimeVul, the means are 42.8% and 54.8%. On the 91 pairs where the fixed version grew by more than 15%, they are 26.4% and 45.4%. The mean paired difference on all 564 pairs is 11.94 percentage points before rounding the two means.

| File | Location in the paper | Contents |
| --- | --- | --- |
| runs.csv | Tables 2, 4–6 and A.3–A.5 | 108 rows, one per dataset, method and seed. The first three counts cover all eligible pairs. The gt15 counts cover the subset with length growth above 15%. |
| decisions.csv | Fig. 7 | CodeBERT outcomes split by matching and differing alarms, followed by sliding-window and standardised CFVul outcomes. |
| transitions.csv | Fig. 7 discussion | For each seed, rows are CodeBERT outcomes and columns are standardised CFVul outcomes on the same 564 pairs. |
| length_groups.csv | Table B.1 | Per-seed outcomes by relative length change in percent. Positive intervals exclude the lower bound and include the upper bound. The equal group accounts for the 25 unchanged lengths. |
| transformations.csv | Table 3 | Seed 13 percentages for 133 selected pairs (74 validation and 59 test), from the frozen transformation report. The original comparison is repeated for convenience. |
| dedup.csv | Table 6, final panel | Seed 13 only, on 1,177 BigVul pairs after deduplication. Compare with seed 13 on the full split in runs.csv. |
| llm_scores.csv | Tables 5 and C.1–C.2 | Score orderings for the single-run LoRA comparisons (seed 13) and the two zero-shot prompt conditions. Untruncated subsets are specific to each condition. |
| llm_decisions.csv | Tables C.2–C.3 | Binary decisions for four API models on all 564 pairs, 526 within the local length limit and 59 in the padding comparison. The fixed-function false positive rate uses 562 distinct fixed functions. |

## Scope and provenance

The ordering counts were aggregated from archived test scores. The API counts come from the corresponding decision summaries. For binary responses, a before-only alarm scores one, an after-only alarm scores zero, and two identical decisions score one half. The 59-pair conditions are original, padding before the fix only, and padding both versions. Model responses are summarised separately from score orderings.

PrimeVul has 564 test pairs (91 above 15% growth), BigVul 1,222 (233), ReVeal 195 (20) and MegaVul 1,712 (287). Vul-LMGNN and TaCCS-DFA use the 433 PrimeVul pairs with graphs for both versions (65 above 15%). The two CFVul outputs on CodeBERT share a checkpoint per seed. A and B follow the component labels in Table 4.

The last seven columns in runs.csv report length-matched AUROC, the two Spearman correlations, overall AUROC, precision, recall and F1 at the precision printed in the supplement. Use the unrounded counts for PairRank. Rounding of the other metrics can affect the last digit of a mean. The counts support verification of ranking percentages and their variation across seeds. Independent recomputation of AUROC, classification metrics and project bootstrap intervals requires finer-grained observations.

[Repository and dataset references](https://github.com/Lingelsh/CFVul/blob/jss-v1.0/reproduction/README.md) · [Release](https://github.com/Lingelsh/CFVul/releases/tag/jss-v1.0)
