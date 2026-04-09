# Releasing

## GitHub

1. Create a new GitHub repository, for example `auf-deutsch`.
2. Push this directory to that repository.
3. Update the GitHub URLs in:
   - `README.md`
   - `setup.py`

## PyPI

1. Create the `auf-deutsch` project on PyPI.
2. Configure PyPI trusted publishing for the GitHub repository.
3. Create a GitHub release or push a version tag like `v0.1.0`.
4. Let the `publish-pypi` workflow publish the package.

## Manual local release check

```bash
rm -rf build dist *.egg-info
python -m build
python -m twine check dist/*
```

## Versioning

- update `src/auf_deutsch/__init__.py`
- tag with the same version prefixed by `v`

Example:

```bash
git tag v0.1.0
git push origin v0.1.0
```
