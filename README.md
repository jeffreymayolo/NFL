# NFL Prediction

This project uses a State Space model to determine NFL team strength.

This model incorporates:
    - Time-varying team abilities (state-space evolution).
    - Contextual home field advantage.
    - Hierarchical QB effects.

## Dependencies
Hatch is reqired to build this project. Hatch can be installed via the following command
```bash
pip install hatch
```

For Ubuntu24.04 machines that restrict global installations, we reccomend installing via pipx
```bash
pipx install hatch
```
Once hatch is installed, all development requirements can be managed using hatch. To create your environment run
```bash
hatch env create
```

**Note:** Manual environment creation with hatch is not necessary. If you run a command with `hatch run` it will automatically detect if the environment exists or if there are new dependencies and create an environment as necessary.

## How to Use
With the environment installed, any command can be run in the hatch environment using hatch as a wrapper. To run predictions using the default arguments run the following
```bash
hatch run predict
```
To specify command line arguments run the following
```bash
hatch run python3 scripts/predict.py {options}
```
Example:
```bash
hatch run python3 scripts/predict.py --start-week 2020
```

## Directory

```bash

```

## Methodology

## Performance

## Potential improvements