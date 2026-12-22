"""Run the shared SpreadsheetBench harness with an explicit unlimited sheet deadline."""
import argparse
import asyncio
import json

from skill_agent.experiments import run_experiment
from skill_agent.storage import read_json


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', required=True)
    parser.add_argument('--resume', action='store_true')
    args = parser.parse_args()
    config = read_json(args.config)
    if (config['benchmark']['factory'] != 'skill_agent.benchmarks.spreadsheetbench:SpreadsheetBenchAdapter'
            or config['run']['timeout_seconds'] is not None):
        raise ValueError('This entry point requires SpreadsheetBench with a null sheet deadline')
    # run_episode passes None to asyncio.wait_for, which then applies no timeout.
    result = asyncio.run(run_experiment(config, resume=args.resume))
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
