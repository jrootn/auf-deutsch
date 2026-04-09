# Contributing

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

## Local checks

```bash
pytest
python -m build
python -m twine check dist/*
auf-deutsch --skip-audio --no-browser
```

## Guidelines

- keep the project self-study focused
- avoid adding hosted-service requirements unless they are optional
- keep packaged assets inside `src/auf_deutsch/`
- prefer changes that keep `pip install .` simple for end users
