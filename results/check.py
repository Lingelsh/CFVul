"""Recompute paper summaries from counts, using only the Python standard library."""

import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev

DATA = Path(__file__).resolve().parent
SEEDS = ('13', '21', '42')
OUTCOMES = ('correct', 'tied', 'reversed')


def read(name):
    with (DATA / name).open(encoding='utf-8', newline='') as stream:
        yield from csv.DictReader(stream)


def counts(row, prefix=''):
    values = tuple(int(row[prefix + label]) for label in OUTCOMES)
    if min(values) < 0 or not sum(values):
        raise ValueError(f'Invalid counts in {row}')
    return values


def pairrank(values):
    correct, tied, _ = values
    return 100 * (correct + tied / 2) / sum(values)


def summary(runs, prefix=''):
    scores = [pairrank(counts(runs[seed], prefix)) for seed in SEEDS]
    return f'{mean(scores):5.1f} ({stdev(scores):4.1f})'


def main_results():
    groups = defaultdict(dict)
    for row in read('runs.csv'):
        key = row['dataset'], row['method']
        seed = row['seed']
        if seed in groups[key]:
            raise ValueError(f'Duplicate seed {seed} for {key}')
        if any(a > b for a, b in zip(counts(row, 'gt15_'), counts(row))):
            raise ValueError(f'Invalid subgroup for {key}')
        groups[key][seed] = row

    print('PairRank in percent, mean (sample SD)')
    print(f'{"Dataset":10} {"Method":36} {"Pairs":>6} {"All":>12} {">15%":>12}')
    for (dataset, method), runs in groups.items():
        sizes = {(sum(counts(r)), sum(counts(r, 'gt15_'))) for r in runs.values()}
        if set(runs) != set(SEEDS) or len(sizes) != 1:
            raise ValueError(f'Inconsistent runs for {dataset}, {method}')
        n, _ = sizes.pop()
        print(f'{dataset:10} {method:36} {n:6} {summary(runs)} {summary(runs, "gt15_")}')

    print('\nBigVul deduplicated, seed 13 only (all and >15%)')
    for row in read('dedup.csv'):
        print(f'{row["method"]:36} {pairrank(counts(row)):.1f} {pairrank(counts(row, "gt15_")):.1f}')
    return {method: rows for (dataset, method), rows in groups.items() if dataset == 'PrimeVul'}


def figure_seven(runs):
    labels = ['CodeBERT', 'Only A', 'CFVul (standardised)']
    same = []
    decisions = list(read('decisions.csv'))
    if sorted(r['seed'] for r in decisions) != sorted(SEEDS):
        raise ValueError('Unexpected seeds in decisions.csv')
    for row in decisions:
        seed = row['seed']
        same_side = counts(row, 'same_')
        different = counts(row, 'different_')
        combined = tuple(a + b for a, b in zip(same_side, different))
        expected = [counts(runs[label][seed]) for label in labels]
        if [combined, counts(row, 'window_'), counts(row, 'cfvul_')] != expected:
            raise ValueError(f'Inconsistent decision counts for seed {seed}')
        same.append(100 * sum(same_side) / sum(combined))

    print(f'\nFig. 7  Same alarm decision for CodeBERT: {mean(same):.1f}%')
    print('Correct, tied and reversed scores (%)')
    for label in labels:
        totals = [sum(c) for c in zip(*(counts(r) for r in runs[label].values()))]
        print(label, *(f'{100 * n / sum(totals):.1f}' for n in totals))

    transitions = list(read('transitions.csv'))
    for seed in SEEDS:
        rows = [r for r in transitions if r['seed'] == seed]
        if sorted(r['codebert'] for r in rows) != sorted(OUTCOMES):
            raise ValueError(f'Missing or duplicate transition for seed {seed}')
        matrix = {r['codebert']: counts(r, 'cfvul_') for r in rows}
        before = tuple(sum(matrix[label]) for label in OUTCOMES)
        after = tuple(map(sum, zip(*matrix.values())))
        if before != counts(runs[labels[0]][seed]) or after != counts(runs[labels[2]][seed]):
            raise ValueError(f'Inconsistent transition totals for seed {seed}')
        print(f'Seed {seed}, tied to correct: {matrix["tied"][0]}/{before[1]}')


def language_models():
    print('\nTables C.1 and C.2  PairRank (%)')
    for row in read('llm_scores.csv'):
        values = counts(row)
        print(row['model'], row['setting'], row['subset'], sum(values), f'{pairrank(values):.1f}')

    print('\nTables C.2 and C.3  Same decision (%) and mean pair score (%)')
    for row in read('llm_decisions.csv'):
        before, both, neither, after = (int(row[k]) for k in ('before_only', 'both', 'neither', 'after_only'))
        values = before, both + neither, after
        same = 100 * (both + neither) / sum(values)
        print(row['model'], row['subset'], sum(values), f'{same:.1f}', f'{pairrank(values):.1f}')


if __name__ == '__main__':
    figure_seven(main_results())
    language_models()
