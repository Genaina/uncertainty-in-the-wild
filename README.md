# Uncertainty in the Wild

This repository accompanies the TAAS paper submission "Uncertainty in the Wild: A Cross-Domain Catalogue of Uncertainty Interactions in Autonomous and Self-Adaptive Systems". The starting point for the collection was a set of uncertainty-interaction examples contributed by seminar participants before and during the UNISON Shonan seminar. These examples were provided by domain experts and reflected systems, models, or scenarios with which the contributors were familiar.

As a result, the project brings together a curated catalogue of cross-domain exemplars of uncertainty interactions in autonomous and self-adaptive systems, along with the analysis scripts used to characterize the catalogue and reproduce the study results. The goal is to make the underlying dataset, the analysis process, and the study findings accessible to researchers and practitioners who want to inspect the evidence, reuse the material, or replicate the reported analysis.

## Why this repository exists

Autonomous and self-adaptive systems must operate under multiple sources of uncertainty arising from their environments, runtime models, adaptation mechanisms, resources, humans, and goals. Although uncertainty management has been widely studied, uncertainty sources are often considered in isolation, even though practical systems frequently exhibit dependencies in which the presence or treatment of one uncertainty affects another.

This repository provides the catalogue and the analysis workflow supporting the study of these interactions across domains such as IT/cloud infrastructures, automotive systems, robotics, healthcare, smart cities, and aerospace. It is intended as a reusable artifact for exploring the collected exemplars, understanding how uncertainty interactions are characterized, and reproducing the analysis reported in the paper.

## Repository structure

- `uip_analysis/` — main analysis package containing the raw catalogue data, coding logic, statistical scripts, and outputs used to reproduce the study.
- `LICENSE` — MIT license for the analysis scripts. The catalogue data are under CC BY 4.0 (`uip_analysis/data/LICENSE`).

Within `uip_analysis/`, you will find the scripts used to run the analysis, including:

- `run_all.py` — executes the full analysis pipeline.
- `rq1.py` to `rq4.py` — individual scripts for the paper's research questions.
- `data/` — the dataset used in the study.
- `output/` — generated tables, figures, and reports.

## How to use this repository

The repository is intended for two main purposes:

1. To inspect the catalogue of uncertainty-interaction exemplars and their characterization.
2. To reproduce the analysis workflow described in the paper.

For reproduction, the analysis scripts are located in the `uip_analysis` directory. From there, you can create a virtual environment, install the dependencies, and run the study.

## Quick start

```bash
cd uip_analysis
python3 -m venv .venv
source .venv/bin/activate    # On Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python run_all.py
```

This will run the analysis pipeline and generate the outputs in `uip_analysis/output/`.

You can also run the research-question-specific scripts directly:

```bash
python rq1.py
python rq2.py
python rq3.py
python rq4.py
```

## Notes

- The analysis is designed to be run from inside the `uip_analysis` directory.
- The project uses Python 3.9 or newer.
- The generated report and associated files are stored in `uip_analysis/output/`.
- The committed outputs were generated with Python 3.14.7, pandas 3.1.1 and matplotlib 3.11.2. `requirements.txt` gives minimum versions only.

## Companion roadmap

The catalogue and the community roadmap *Uncertainty Interaction in Software-Intensive Systems: A Community Roadmap* (ACM Transactions on Autonomous and Adaptive Systems 21(4), article 31, [doi:10.1145/3846384](https://doi.org/10.1145/3846384)) both come from the UNISON Shonan seminar (Meeting 232). The roadmap is conceptual and prospective, and the catalogue is empirical and retrospective. Section 9 of the paper relates the two. Its Table 13 labels the paper's findings F-U (conceptual foundation), F-A (analysis), F-M (mitigation) and F-T (tooling), mirroring the roadmap's challenge prefixes, and every finding that rests on the catalogue's frequencies can be reproduced with the scripts in `uip_analysis/`.

## How to cite

If you use the catalogue or the scripts, please cite the paper. GitHub's "Cite this repository" button gives the entry from `CITATION.cff`.

## License

The analysis scripts are released under the MIT License (`LICENSE`). The catalogue in `uip_analysis/data/` and the generated outputs in `uip_analysis/output/`, which reproduce excerpts of it, are released under the [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/) (`uip_analysis/data/LICENSE`). When reusing the catalogue, please credit it by citing the paper.
