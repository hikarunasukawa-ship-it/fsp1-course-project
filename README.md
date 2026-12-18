# Human FSP1 course report — Jupyter Book source

HCC analysis verified. Local HTML build completed. GitHub Pages deployment is configured in `.github/workflows/deploy.yml`.

## Build locally
Use a separate Python environment from the analysis kernel:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter-book build . --warningiserror --keep-going
```

Open `_build/html/index.html`, or serve that folder with `python -m http.server`.
This project intentionally pins the legacy Sphinx-based Jupyter Book 1 format;
Jupyter Book 2 uses a different source/build system.

## Publication
Use a dedicated repository, for example `fsp1-course-project`, under the author's
GitHub account. Upload this folder's **contents** to the repository root, including
`.github/workflows/deploy.yml`. In repository Settings > Pages choose GitHub Actions.
Commit/push main (or run the workflow manually), then check the deployment URL.
The included workflow is prepared from official Jupyter Book deployment guidance,
and builds the book on pushes to main.


## Report and analysis
Seven required report pages are in `_toc.yml`. The report does not execute or
repeat analysis code. `notebooks/FSP1_analysis_HCC.ipynb` is the actual HCC-executed
notebook supplied by the author. The reproduction ZIP contains saved inputs and
the clean notebook. Figure PNGs were extracted from the HCC notebook outputs;
numeric tables were checked against its validated reference-matching results.


## Repository

https://github.com/hikarunasukawa-ship-it/fsp1-course-project
