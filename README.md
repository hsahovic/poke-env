# Poke-env: Python Interface for Pokemon Showdown Bots

[![PyPI version fury.io](https://badge.fury.io/py/poke-env.svg)](https://pypi.python.org/pypi/poke-env/)
[![PyPI pyversions](https://img.shields.io/pypi/pyversions/poke-env.svg)](https://pypi.python.org/pypi/poke-env/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Documentation Status](https://readthedocs.org/projects/poke-env/badge/?version=stable)](https://poke-env.readthedocs.io/en/stable/?badge=stable)
[![codecov](https://codecov.io/gh/hsahovic/poke-env/branch/master/graph/badge.svg)](https://codecov.io/gh/hsahovic/poke-env)
[![pkmn.ai Discord](https://img.shields.io/badge/Discord-pkmn.ai-5865F2.svg?logo=discord&logoColor=white)](https://discord.com/invite/7GgnUhc)

`poke-env` is a Python library for building scripted agents, self-play
experiments, and reinforcement learning workflows on
[Pokemon Showdown](https://pokemonshowdown.com/).

If you're interested in Pokémon AI, browse the
[projects and papers on pkmn.ai](https://pkmn.ai/projects/) and
**[join the community on Discord](https://discord.com/invite/7GgnUhc)**.

![A simple agent in action](rl-gif.gif)

## Installation

This project requires Python >= 3.10 and access to a
[Pokemon Showdown](https://github.com/smogon/pokemon-showdown) server. For
training and local development, running your own server is strongly
recommended.

```
pip install poke-env
```

You can use [smogon's server](https://play.pokemonshowdown.com/) to try out your agents against humans, but having a development server is strongly recommended. In particular, it is recommended to use the `--no-security` flag to run a local server with most rate limiting and throttling turned off. Please refer to [the docs](https://poke-env.readthedocs.io/en/stable/getting_started.html#configuring-a-showdown-server) for detailed setup instructions.


```
git clone https://github.com/smogon/pokemon-showdown.git
cd pokemon-showdown
npm install
cp config/config-example.js config/config.js
node pokemon-showdown start --no-security
```

## First local battle

Once your local server is running, the quickest way to verify your setup is to
run two built-in players against each other. `RandomPlayer` uses the default
localhost server configuration, so this script should work as-is:

```python
import asyncio

from poke_env.player import RandomPlayer


async def main():
    player_1 = RandomPlayer(max_concurrent_battles=1)
    player_2 = RandomPlayer(max_concurrent_battles=1)

    await player_1.battle_against(player_2, n_battles=1)

    print(f"Finished battles: {player_1.n_finished_battles}")
    print(f"Player 1 wins: {player_1.n_won_battles}")


if __name__ == "__main__":
    asyncio.run(main())
```

To build your own bot, subclass `Player` and override `choose_move`. The
quickstart guide walks through that step by step.

You can test your bot against other bots on [pkmn.bot](https://pkmn.bot/) and
[vgc.bot](https://vgc.bot/).

## Documentation and examples

Documentation, detailed examples, and starting code are available
[on Read the Docs](https://poke-env.readthedocs.io/en/stable/).

Useful entry points:

- [Getting started](https://poke-env.readthedocs.io/en/stable/getting_started.html)
- [Example guides](https://poke-env.readthedocs.io/en/stable/examples/index.html)

## Projects using `poke-env`

- [Jaxcalibur](https://jaxcalibur.github.io/) is a self-play reinforcement
  learning bot that reached #1 on the Generation 9 Random Battle ladder.
- [Pokémon Team](https://pokemon-team.com/) uses the `poke-env` teambuilding
  algorithm to generate Pokémon Showdown teams from Smogon usage statistics.
- [Algorithmic Pokémon Teambuilding](https://sahovic.fr/algorithmic-pokemon-teambuilding.html)
  explores team optimization using simulated battles and statistical models.
- [Metamon](https://github.com/UT-Austin-RPL/metamon/tree/main) is a collection of models, datasets and utilities related to Pokémon RL
- [PokéChamp](https://github.com/sethkarten/pokechamp) combines large language
  models with minimax search for competitive Pokémon battles.
- [PokéLLMon](https://github.com/git-disl/PokeLLMon) is a large language model
  agent for Pokémon battles using knowledge retrieval and in-context learning.
- [VGC-Bench](https://github.com/cameronangliss/vgc-bench) is a benchmark for
  Pokémon VGC with reinforcement learning, behavior cloning, LLM, and heuristic agents.
- [Laplace](https://github.com/influxtion/Laplace-Pokemon-Showdown-AI) is a
  Generation 9 Random Battle bot using Monte Carlo tree search and a trained value network.
- [Game Autoresearch Bench](https://gameautoresearch.github.io/) evaluates how
  well AI agents train game-playing bots under a fixed compute budget, including
  a Pokémon Showdown task.

## Development version

You can also clone the latest master version with:

```
git clone https://github.com/hsahovic/poke-env.git
```

Dependencies and development dependencies can then be installed with:

```
cd poke-env
uv sync --dev
```

Run development commands through `uv run`, for example `uv run pytest unit_tests/`.

## Acknowledgements

This project is a follow-up of a group project from an artificial intelligence class at [Ecole Polytechnique](https://www.polytechnique.edu/).

You can find the original repository [here](https://github.com/hsahovic/inf581-project). It is partially inspired by the [showdown-battle-bot project](https://github.com/Synedh/showdown-battle-bot). Of course, none of these would have been possible without [Pokemon Showdown](https://github.com/smogon/pokemon-showdown).

Team data comes from [Smogon forums' RMT section](https://www.smogon.com/).

## Data

Data files are adapted versions of the `js` data files from
[Pokemon Showdown](https://github.com/smogon/pokemon-showdown).

## License
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Citing `poke-env`

```bibtex
@misc{poke_env,
    author       = {Haris Sahovic},
    title        = {Poke-env: pokemon AI in python},
    url          = {https://github.com/hsahovic/poke-env}
}
```
