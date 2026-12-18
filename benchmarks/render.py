# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///

"""Render benchmark tables, CSVs and figures from portable archives."""

import argparse
import csv
import io
import json
import statistics
from pathlib import Path

import matplotlib

matplotlib.use('svg')
from matplotlib import pyplot as plt
from matplotlib.colors import ListedColormap


ROOT = Path(__file__).resolve().parent
SUITES = {'memory': 'memory/gpu', 'speed': 'speed', 'fixed-seed': 'fixed-seed'}
PROFILES = {
    'gguf-qwen-windows': 'GGUF · Qwen Q4_K_M',
    'gguf-windows': 'GGUF · Unsloth encoder',
    'lite': 'Lite NVFP4 · NF4',
    'nvfp4': 'Official NVFP4 · BF16',
    'nvfp4-nf4': 'Official NVFP4 · NF4',
    'nvfp4-nf4-offline': 'Official NVFP4 · NF4 offline',
}
CHECKS = {
    'primary_repeat': 'Primary repeat', 'second_repeat': 'Second repeat',
    'seed_changes_image': 'Changed seed', 'prompt_changes_image': 'Changed prompt',
    'restart_reproduces_primary': 'Fresh worker',
}
METHOD = {
    'memory': 'Device samples cover pre-load baseline, load, residency, first request, warmups and measured calls. '
              'Additional peak is baseline minimum free minus the lowest free sample after startup. '
              'The generation peak covers measured calls. Failed cases retain partial telemetry in their archives.',
    'speed': 'Time spans loopback HTTP request start to receipt of the complete response containing the PNG. '
             'Median, range, mean and population standard deviation use measured requests after two warmups. '
             'Loading, first request and warmups are tracked separately. The speed runs use no periodic VRAM polling.',
    'fixed-seed': 'Compare decoded RGB hashes within a worker, under a changed seed and prompt, and after restart. '
                  'The checks apply to the listed encoder and runtime profiles on this stack.',
}


def measured_calls(case):
    return [call for call in case['calls'] if call['name'].startswith('measured-')]


def memory_stats(case):
    stages = case['device_memory_mib']
    minimum_free = min((value['min_free_mib'] for key, value in stages.items() if key != 'baseline'), default=None)
    baseline_free = stages.get('baseline', {}).get('min_free_mib')
    demand = baseline_free - minimum_free if case['status'] == 'passed' else None
    torch = case.get('torch_memory_mib', {})
    measured = [torch['calls'][call['name']] for call in measured_calls(case) if torch]
    return {
        'Baseline free (MiB)': baseline_free,
        'Load device peak (MiB)': stages.get('load', {}).get('peak_used_mib'),
        'Min free (MiB)': minimum_free,
        'Additional peak (MiB)': demand,
        'Generation device peak (MiB)': stages.get('generation', {}).get('peak_used_mib'),
        'Load allocated (MiB)': torch.get('load', {}).get('peak_allocated_mib'),
        'Load reserved (MiB)': torch.get('load', {}).get('peak_reserved_mib'),
        'Generation allocated (MiB)': max((row['peak_allocated_mib'] for row in measured), default=None),
        'Generation reserved (MiB)': max((row['peak_reserved_mib'] for row in measured), default=None),
    }


def speed_stats(case):
    times = [call['http_seconds'] for call in measured_calls(case)]
    return {
        'Samples': len(times),
        'Ready (s)': case.get('load_to_http_ready_seconds'),
        'First (s)': next((call['http_seconds'] for call in case['calls'] if call['name'] == 'first'), None),
        'Median (s)': statistics.median(times) if times else None,
        'Mean (s)': statistics.mean(times) if times else None,
        'Std dev (s)': statistics.pstdev(times) if times else None,
        'Min (s)': min(times, default=None),
        'Max (s)': max(times, default=None),
    }


def stats(suite, case):
    if suite == 'memory':
        return memory_stats(case)
    if suite == 'speed':
        return speed_stats(case)
    return {label: 'pass' if case['checks'][key] else 'fail' for key, label in CHECKS.items()}


def resolution(case):
    return case['resolution'].replace('x', '×')


def profile(case):
    return PROFILES[case['backend']]


def sort_case(case):
    width, height = map(int, case['resolution'].split('x'))
    return case['steps'], width * height, case['vae_tile_size'] or 0, case['backend'], case['id']


def save(path, text, check):
    if check:
        if not path.exists() or path.read_text(encoding='utf-8') != text:
            raise SystemExit(f'Generated artifact differs: {path.relative_to(ROOT)}')
    else:
        path.write_text(text, encoding='utf-8', newline='\n')


def display(value):
    if value is None:
        return '—'
    return f'{value:.2f}' if isinstance(value, float) else str(value)


def write_reports(suite, folder, runs, check):
    columns = ['Profile', 'Resolution', 'Steps', 'VAE tile (px)', 'Status']
    rows = []
    for path, archive in runs:
        records = []
        for case in sorted(archive['rows'], key=sort_case):
            record = dict(zip(columns, (profile(case), resolution(case), case['steps'],
                                       case['vae_tile_size'], case['status']), strict=True))
            record.update(stats(suite, case))
            rows.append((path, record))
            records.append({'Case': case['id'], **record, 'Failure': case.get('failure', '')})
        stream = io.StringIO(newline='')
        writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)
        save(path.with_suffix('.csv'), stream.getvalue(), check)

    if suite == 'memory':
        columns += ['Baseline free (MiB)', 'Load device peak (MiB)', 'Min free (MiB)',
                    'Additional peak (MiB)', 'Generation device peak (MiB)', 'Generation reserved (MiB)']
    elif suite == 'speed':
        columns += ['Samples', 'First (s)', 'Median (s)', 'Min (s)', 'Max (s)']
    else:
        columns += list(CHECKS.values())
    title = suite.replace('-', ' ').capitalize()
    table = [f'# {title} benchmark history', '', METHOD[suite], '',
             '| Run | ' + ' | '.join(columns) + ' |', '| --- |' + ' --- |' * len(columns)]
    for path, record in rows:
        values = ' | '.join(display(record[key]) for key in columns)
        table.append(f'| [{path.stem}](runs/{path.name}) | {values} |')
    save(folder / 'BENCHMARKS.md', '\n'.join(table) + '\n', check)

    path, latest = runs[-1]
    gpu = latest['gpu']
    detail = [f'# {title} details', '', f"{gpu['name']}, driver {gpu['driver']}, {gpu['context']}.", '',
              METHOD[suite], '', f'Latest archive [{path.stem}](runs/{path.name}) and [CSV](runs/{path.stem}.csv).', '']
    for case in latest['rows']:
        if 'failure' in case:
            detail.append(f'- `{case["id"]}`. {case["failure"]}')
    detail.extend(('', 'See the [methodology](../../README.md).' if suite == 'memory'
                   else 'See the [methodology](../README.md).'))
    save(folder / 'DETAILS.md', '\n'.join(detail) + '\n', check)


def performance_figure(suite, cases):
    metric = 'Additional peak (MiB)' if suite == 'memory' else 'Median (s)'
    groups = sorted({case['steps'] for case in cases})
    heights = [1 + sum(case['steps'] == steps and case['status'] == 'passed' for case in cases) for steps in groups]
    fig, axes = plt.subplots(len(groups), 1, figsize=(10, 2 + sum(heights) * .40),
                             height_ratios=heights, squeeze=False)
    for ax, steps in zip(axes.flat, groups, strict=True):
        cohort = [case for case in cases if case['steps'] == steps and case['status'] == 'passed']
        values = [stats(suite, case) for case in cohort]
        y = list(range(len(cohort)))
        ticks = [f'{profile(case)}  ·  {resolution(case)}  ·  ' +
                 (f'{case["vae_tile_size"]} px tiles' if case['vae_tile_size'] else 'untiled') for case in cohort]
        extra = {} if suite == 'memory' else {'xerr': ([v[metric] - v['Min (s)'] for v in values],
                                                        [v['Max (s)'] - v[metric] for v in values]), 'capsize': 3}
        colors = ['#147d92' if case['backend'].startswith('gguf') else '#94661b' for case in cohort]
        ax.barh(y, [v[metric] for v in values], color=colors, height=.60, **extra)
        ax.set_yticks(y, ticks, fontsize=8.5)
        ax.invert_yaxis()
        ax.set_title(f'{steps} steps', loc='left', fontsize=11)
        ax.set_xlabel(metric)
        ax.grid(axis='x', alpha=.20)
    title = ('Estimated additional peak VRAM' if suite == 'memory'
             else 'Warm HTTP latency · median and measured min–max')
    return fig, title


def seed_figure(cases):
    fig, ax = plt.subplots(figsize=(9, 2.75))
    checks = [[int(case['checks'][key]) for key in CHECKS] for case in cases]
    ax.imshow(checks, cmap=ListedColormap(['#f4c2ac', '#b6e0d9']), vmin=0, vmax=1, aspect='auto')
    ax.set_xticks(range(len(CHECKS)), CHECKS.values(), fontsize=9)
    ax.set_yticks(range(len(cases)), [f'{profile(case)} · {resolution(case)} · {case["steps"]} steps' for case in cases], fontsize=9)
    for y, row in enumerate(checks):
        for x, passed in enumerate(row):
            ax.text(x, y, 'Pass' if passed else 'Fail', ha='center', va='center', color='#23313b', fontsize=9)
    return fig, 'Fixed-seed RGB controls'


def write_plot(suite, latest, check):
    cases = sorted(latest['rows'], key=sort_case)
    fig, title = seed_figure(cases) if suite == 'fixed-seed' else performance_figure(suite, cases)
    gpu = latest['gpu']
    fig.suptitle(f"{title}\n{gpu['name']} · {gpu['context']} · {latest['date']}", fontsize=12)
    if suite == 'memory':
        failed = sum(case['status'] != 'passed' for case in cases)
        fig.text(.5, .025, f'{failed} failed cases are documented in the memory history.', ha='center', fontsize=8)
    fig.tight_layout(rect=(0, .05, 1, .90))
    buffer = io.StringIO()
    fig.savefig(buffer, format='svg', metadata={'Date': None})
    plt.close(fig)
    save(ROOT / f'{suite}.svg', buffer.getvalue(), check)


def write_index(latest, check):
    index = [
        '# Benchmark summaries', '',
        'Four-step capacity tests and the initial 16-step comparisons remain separate within each suite.', '',
        '| Suite | Latest archive | Results | Chart |', '| --- | --- | --- | --- |',
    ]
    for suite, label in [('memory', 'GPU memory'), ('speed', 'Generation speed'), ('fixed-seed', 'Fixed seed')]:
        folder = SUITES[suite]
        run = latest[suite]['run_id']
        index.append(f'| {label} | [{run}]({folder}/runs/{run}.json) | [History]({folder}/BENCHMARKS.md) · '
                     f'[Details]({folder}/DETAILS.md) | [Chart]({suite}.svg) |')
    index.extend(('', '## Four-step runtime pilot', '',
                  'Shared RTX 5070 Ti, batch one. Memory and latency come from separate workers.', '',
                  '| Runtime | Output | VAE tiles | Additional peak VRAM (MiB) | Warm median (s) |',
                  '| --- | --- | --- | ---: | ---: |'))
    pilot = 'runs/2026-12-18-pilot.json'
    memory = json.loads((ROOT / SUITES['memory'] / pilot).read_text(encoding='utf-8'))
    speed = json.loads((ROOT / SUITES['speed'] / pilot).read_text(encoding='utf-8'))
    identity = ('backend', 'resolution', 'vae_tile_size', 'steps', 'primary_prompt')
    timings = {tuple(case[key] for key in identity): speed_stats(case)['Median (s)'] for case in speed['rows']}
    for case in sorted(memory['rows'], key=sort_case):
        if case['steps'] == 4 and case['status'] == 'passed':
            median = timings[tuple(case[key] for key in identity)]
            tile = f'{case["vae_tile_size"]} px' if case['vae_tile_size'] else 'Off'
            demand = memory_stats(case)['Additional peak (MiB)']
            index.append(f'| {profile(case)} | {resolution(case)} | {tile} | {demand:,} | {median:.2f} |')
    index.extend(('', '**GGUF Q4 is the studio default** with VAE tiling off. Nunchaku Lite NVFP4 is the planned '
                  'option for systems with more available VRAM. UHD with tiling passed the capacity run for both '
                  'backends and showed visible quality loss in the reviewed examples. '
                  '[Studio direction and methodology](README.md) · [Quality observations and smoke tests](history/README.md)'))
    save(ROOT / 'BENCHMARKS.md', '\n'.join(index) + '\n', check)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plots-only', action='store_true')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    matplotlib.rcParams.update({'svg.hashsalt': 'flux3-klein-studio', 'svg.fonttype': 'none', 'font.family': 'DejaVu Sans'})
    latest = {}
    for suite, relative in SUITES.items():
        folder = ROOT / relative
        runs = [(path, json.loads(path.read_text(encoding='utf-8'))) for path in sorted(folder.glob('runs/*.json'))]
        if not args.plots_only:
            write_reports(suite, folder, runs, args.check)
        latest[suite] = runs[-1][1]
        write_plot(suite, latest[suite], args.check)
    if not args.plots_only:
        write_index(latest, args.check)


if __name__ == '__main__':
    main()
