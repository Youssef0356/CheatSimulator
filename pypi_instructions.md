# How to Upload `cgemini` to PyPI

Follow these steps to publish your package to the Python Package Index (PyPI).

### 1. Install Build Tools
You need `build` and `twine` installed.
```bash
pip install build twine
```

### 2. Build the Package
Run this command in the project root (`/home/youssef356/Documents/AIROBOT`):
```bash
python3 -m build
```
This will create a `dist/` directory containing `.tar.gz` and `.whl` files.

### 3. Create a PyPI Account
If you haven't already, register at [pypi.org](https://pypi.org/).

### 4. Upload to PyPI
Run `twine` to upload (you will be prompted for your username/password or API token):
```bash
python3 -m twine upload dist/*
```

### 5. Install from PyPI
Once uploaded, you (or anyone) can install it using:
```bash
pip install cgemini
```
*(Note: If the name `cgemini` is already taken on PyPI, you will need to change the `name` in `setup.py` to something unique, e.g., `cgemini-yourusername`)*.
