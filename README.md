# CFVul: Function-level vulnerability detection via counterfactual ranking constraints

[Download the submission results](https://github.com/Lingelsh/CFVul/releases/download/jss-v1.0/CFVul-results.zip) · [Browse the tables and verification script](results/)

The submission results cover 36 comparisons with seeds 13, 21 and 42, plus separately reported single-run and language-model evaluations. On 564 PrimeVul test pairs, mean PairRank was 42.8% for CodeBERT, 38.1% with sliding windows alone and 54.8% for the length-standardised CFVul output. The proportion of exact ties fell from 35.1% to 0.6% between CodeBERT and CFVul.

Run `python3 results/check.py` from the repository root or the extracted results archive. The check uses only the Python standard library. [The results guide](results/README.md) maps the files to the manuscript and describes which quantities can be recalculated.

## Earlier release

The files under `reproduction/` contain the earlier frozen evaluations. In particular, the PrimeVul results of 41.9% and 59.4% are from seed 13. Use the counts under `results/` for the three-run means. The [original snapshot](https://github.com/Lingelsh/CFVul/tree/f67d7995ba0dc083a27ac350465ab04cf2f21574) accompanies the earlier manuscript.

### Recompute the earlier evaluation metrics

Use Python 3.11 or newer. The frozen score tables can be evaluated on CPU without downloading datasets or model weights.

```sh
python -m pip install -r requirements-eval.txt
python scripts/reproduce_metrics.py > paper-metrics.csv
python scripts/reproduce_metrics.py --transformations > transformation-metrics.json
```

The [data documentation](reproduction/README.md) describes the upstream datasets, retained pair metadata, score columns, and code-transformation conditions.

### Train on PrimeVul

Download the official original-release PrimeVul splits from the [upstream repository](https://github.com/DLVulDet/PrimeVul#-primevul-dataset) and the CodeBERT revision recorded in the [checkpoint metadata](reproduction/protocol/primevul-checkpoints.json). The training configurations target CUDA.

```sh
python -m pip install -r requirements.txt
python scripts/prepare_dataset.py --input path/to/official/primevul --output data/primevul
export PYTHONPATH=src
python -m cfvul train --config configs/primevul-codebert.json --model path/to/codebert --local-files-only
python -m cfvul train --config configs/primevul-cfa.json --model path/to/codebert --local-files-only
python -m cfvul score --run runs/primevul-cfa/cfa/seed13 --split test --device cuda
```

## License

The repository code and documentation are available under the [MIT license](LICENSE). Obtain the datasets and pretrained models from their upstream maintainers under their respective terms.
