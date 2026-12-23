# Reproducing the RQ1–RQ4 analysis of "Uncertainty in the Wild"

This package reproduces the cross-case analysis (Sections 6.1–6.4) of the paper *Uncertainty in the Wild: A Cross-Domain Catalogue of
Uncertainty Interactions in Autonomous and Self-Adaptive Systems*. It takes the catalogue of 18 uncertainty-interaction exemplars
(CS1–CS18), computes the frequencies, tables and figures of each research question (RQ1–RQ4), and prints the verbatim text that supports the
codes and assignments behind them.

## Quick start
Requirements: Python 3.9 or newer and `git`. The committed outputs were generated with Python 3.14.7, pandas 3.1.1 and matplotlib 3.11.2. The steps use a virtual environment, which works on macOS, Linux and Windows and avoids the
`externally-managed-environment` error raised by system-managed Python installations (e.g., Homebrew).

```bash
git clone https://github.com/Genaina/uncertainty-in-the-wild.git
cd uncertainty-in-the-wild/uip_analysis

python3 -m venv .venv                          # create the environment (once)
source .venv/bin/activate                      # activate it (Windows PowerShell: .venv\Scripts\Activate.ps1)
python -m pip install -r requirements.txt      # install pandas and matplotlib (once)
python run_all.py                              # run RQ1..RQ4: prints the report and writes everything to output/
```
- Run the commands **from inside the `uip_analysis` folder**. After activation the prompt starts with `(.venv)`; from then on use `python`
  and `python -m pip` (not `python3`/`pip`) so that the packages and the interpreter always match.
- In later sessions only `source .venv/bin/activate` and `python run_all.py` are needed.
- A single research question can be run on its own: `python rq1.py` (… `rq4.py`).
- `ModuleNotFoundError: No module named 'pandas'` means the environment is not activated (or the install step was skipped).
  Check with `python -m pip show pandas`.
- Output: `output/full_report.txt` holds the complete printed report, and every table is also saved as a CSV (plus two PNG figures) in `output/`.

## Package layout
| Path | Content |
|---|---|
| `data/artifacts_case_studies_raw.csv` | The catalogue: one row per exemplar with the contributors' answers to the characterisation template, as curated by the authors |
| `data/manual_interaction_counts.csv` | Manual coding of the interaction categories per exemplar (used by RQ1) |
| `requirements.txt` | Python dependencies (pandas, matplotlib) |
| `common.py` | CSV loading, domain map (Table 3 / Fig. 1) and small formatting helpers |
| `coding.py` | Rule-based coding of the verbatim fields (follows the operational coding rules of Section 3.4) |
| `analyst_assignments.py` | The case assignments of the analyst-derived results (the source and mechanism lists of Sections 6.2.2 and 6.2.3, and Tables 7, 9, 10, 11), used as input; the scripts show the text that supports each one |
| `rq1.py` … `rq4.py` | One script per research question |
| `run_all.py` | Runs the four scripts in order |

## Input data
**`artifacts_case_studies_raw.csv`** — comma-separated, UTF-8 (GitHub renders it as an interactive table). Columns: `ID`, `Participant(s)`, `Case Study (Domains)`, `Summary`,
and the template fields `Uncertainty Sources (verbatim)`, `Uncertainty Interaction Category`, `Uncertainty Nature`, `Abstraction Gap`,
`Impact`, `Level of Preparedness`, `Applicability Conditions`, `Lifecycle Stage`, `Trade-offs`, `Strategy`.
The *problem space* (sources, interaction category, nature, abstraction gap, impact) feeds RQ1–RQ3; the *solution space*
(preparedness, applicability, lifecycle, trade-offs, strategy) feeds RQ4. Fields that a contributor left empty are recorded as `Not provided` (one convention for every field, including empty entries inside labelled answers) and are treated as
**missing information, never as negative evidence** (Section 3.4). Answers such as "unknown" or "N/A in this case" are the contributors' own answers and are kept verbatim.
The catalogue is the authors' curated transcription of the contributors' characterisation forms: answers keep the contributors' wording,
and long answers (notably `Impact` and `Abstraction Gap`) are condensed. The original contributor forms are available from the authors upon request.

**`manual_interaction_counts.csv`** — columns `ID, conflict, dominance, augmentation, independence, label_only, analyst_derived`.
Each value is the number of documented interaction instances of that category in the exemplar; a category counts once per exemplar
when the value is ≥ 1 (Section 3.4, rule 1). Coding protocol, applied to the `Uncertainty Interaction Category` text:
- a category is coded when the text describes it for the case; the contributors' tentative marks such as `(Possible)` are coded;
- a word such as "(dominant)" attached to another label is not a separate category; answers marked "N/A" are not coded;
- `label_only = 1` flags the four exemplars (CS4, CS7, CS8, CS14) whose contributors selected interaction categories but justified them
  only with the template definitions, without case-specific text. The contributor's selection is what is coded: the line written above the
  definitions when there is one (CS4: "Uncertainties may exist in all four categories, depending on their interaction at run time";
  CS8 and CS14: "Independent"), otherwise the categories whose definitions were kept (CS7: augmentation and conflict).
  `rq1.py` also prints the counts without these four exemplars as a sensitivity check.
- `analyst_derived = 1` flags CS9, whose contributor described directional dependencies between sources (`U7 -> U5`, `U1 -> U5`,
  `U7 -> U5 -> U1`) without naming a category; the authors coded them as dominance and augmentation. `rq1.py` also prints the counts
  without the label-only and analyst-derived exemplars.

**Primary domain.** Each exemplar has one primary domain (Table 3, six domains: Automotive, IT/Cloud, Robotics, Healthcare, Smart City, Aerospace),
defined by the type of system under study rather than by its deployment context. CS5 (a hospital service robot with a human in the loop)
and CS12 (a hospital robot delivering lab samples) are tagged `Healthcare/Robotics` in the CSV and counted as Robotics.

## Results at a glance (what a correct run prints)
| RQ | Result |
|---|---|
| RQ1 | Dominance 9/18, conflict 12/18, augmentation 12/18, independence 4/18; heterogeneous interactions 16/18 |
| RQ2 | Cross-layer 14/18, same/partial level 4/18 (CS4, CS6, CS7, CS10) |
| RQ3 | Multi-dimensional impact 15/18, generic/template 3/18 (CS8, CS10, CS14) |
| RQ4 | Counts per preparedness dimension, strategy category and lifecycle stage printed from the parsed text (see below) |

## What each script computes

### RQ1 — What types of uncertainty interactions are observed? (`rq1.py`, Section 6.1)
1. **Domain distribution** (Fig. 1).
2. **Interaction categories** (dominance, conflict, augmentation, independence), counted per exemplar from `manual_interaction_counts.csv`,
   in total (Section 6.1.1) and per domain (Fig. 3). As a cross-check, `coding.py` codes the verbatim text automatically under three criteria:
   *strict* (explicit evidence only), *lenient* (+ tentative marks such as `(Possible)`), *full* (+ label-only answers and analyst-derived codes); the script reports whether the
   automatic rule reproduces the manual coding. The *full* criterion reproduces the manual coding exactly (9/12/12/4); *strict* and *lenient* show how many
   category codes rest on contributor text (6/10/9/1 and 7/10/9/1), the difference being the four label-only exemplars and CS9.
   The report then prints an **evidence section**: for every category, the cases counted, split into *explicit text*, *tentative mark*, *label-only* and *analyst-derived*, with the
   excerpt that supports each code, and it confirms that the manual coding is fully explained by these four layers (`rq1_interaction_evidence.csv` holds the full excerpts).
3. **Interaction nature** (Section 6.1.2, Table 4): an exemplar is *heterogeneous* unless its `Uncertainty Nature` field says homogeneous.

Outputs: `rq1_domain_distribution.csv`, `rq1_category_counts.csv`, `rq1_manual_flags.csv`, `rq1_category_by_domain.csv`, `rq1_nature_by_domain.csv`,
`rq1_interaction_coding_per_case.csv`, `rq1_interaction_evidence.csv`, `rq1_fig_domains.png`, `rq1_fig_categories.png`.

### RQ2 — Which sources, abstraction levels and causal mechanisms participate? (`rq2.py`, Section 6.2)
1. **Abstraction gap** (Section 6.2.1, Table 5): *same/partial level* when the `Abstraction Gap` field says "same" or is empty, *cross-layer* otherwise.
2. **Uncertainty sources** (Section 6.2.2): the kinds of source of each category (environment, resources, model, adaptation functions, goals) and the
   exemplars assigned to each, as listed in the paper. For every assigned exemplar the script shows the supporting excerpt, searched in
   `Uncertainty Sources (verbatim)` first and then in `Applicability Conditions` and `Summary`.
3. **Causal mechanisms** (Section 6.2.3): propagation, amplification, dominance and trade-off/conflict, with the exemplars assigned to each and the
   supporting excerpt, searched in the interaction, impact, trade-off, abstraction and summary fields.

Outputs: `rq2_abstraction_by_domain.csv`, `rq2_sources_evidence.csv`, `rq2_mechanisms_evidence.csv`.
The assignments of items 2 and 3 are the authors' reading of the exemplars (`analyst_assignments.py`); the excerpts are located by keyword search,
and the report flags any assigned exemplar for which no supporting excerpt is found.

### RQ3 — What operational impacts are associated with the interactions? (`rq3.py`, Section 6.3)
1. **Impact characterisation** (Section 6.3.1, Table 6): *generic/template* when the `Impact` field is explicitly marked as generic or template text, *multi-dimensional* otherwise (Section 3.4, rule 4).
2. **Affected quality dimensions** (Section 6.3.2, Table 7): safety, performance, reliability & availability, mission success, human factors & trust, resource efficiency/cost.
   Table 7 is an analyst reading of each exemplar, so the script does not recompute it. For every case assigned to a dimension it shows the supporting text:
   the `Impact` field itself (primary evidence) or the `Trade-offs` / `Summary` fields (secondary evidence), and it reports how many assigned cases are supported by the `Impact` field alone and by any field.
   CS8 is listed under performance because its problem description reports tail-latency (p95/p99) effects, as its `Impact` field repeats the template text.
   The metrics reported by CS4 and CS7 (number and duration of violations, fairness, number of adaptations) fit none of the six dimensions, so these cases are not listed.

Outputs: `rq3_impact_coding_per_case.csv`, `rq3_impact_class_by_domain.csv`, `rq3_quality_dimensions.csv`, `rq3_quality_dimension_evidence.csv`.

### RQ4 — Which mechanisms address the interactions, and under what conditions? (`rq4.py`, Section 6.4)
1. **Preparedness** (Table 8): the `Level of Preparedness` text is split on the labels Awareness, Prevention, Detectability, Representation, Comprehension (= Understanding) and Mitigation;
   a capability is *reported* when its segment has non-empty, non-negative content ("Limited"/"Partial" count as partial capability; "cannot…", "unknown" and "(blank)" do not).
2. **Strategy** (Table 12): the `Strategy` field is split on Detection / Representation / Analysis / Mitigation; entries such as "unknown" or "blank" are not counted.
3. **Tables 8 and 12**: for every dimension the script lists the cases that report it, each with the supporting entry of the verbatim text.
4. **Lifecycle stage** (Section 6.4.3): design-time, runtime or both, from the `Lifecycle Stage` field. Table 10 (lifecycle activities) is analyst-derived; its case counts are only printed.
5. **Applicability conditions** (Table 9) and **trade-offs** (Table 11): these categories are assigned by the analyst, so for every assigned case the script shows the excerpt of the `Applicability Conditions` /
   `Trade-offs` field that supports the assignment, and reports any assigned case without supporting text.
6. **Coverage**: how many of the solution-space fields each exemplar filled in (relevant for the threats to validity).

Outputs: `rq4_preparedness_per_case.csv`, `rq4_strategy_per_case.csv`, `rq4_lifecycle_per_case.csv`, `rq4_solution_space_coverage.csv`,
`rq4_table8_cases.csv`, `rq4_table12_cases.csv`, `rq4_table8_evidence.csv`, `rq4_table12_evidence.csv`, `rq4_table9_evidence.csv`, `rq4_table11_evidence.csv`.

## How to read the report
- **RQ1–RQ3 problem-space results** (interaction categories, interaction nature, abstraction gap, impact class and their per-domain tables and figures) are fully determined by the data and the coding rules.
  For the interaction categories the report also prints the supporting excerpt of every code.
- **Tables 8 and 12 (RQ4)** are computed by parsing the labelled entries of the verbatim answers; each case listed under a dimension is shown with the entry that supports it.
  A case whose answer has no labelled entry for a dimension (for example, an answer written as a single sentence) is not listed for that dimension.
  The paper additionally credits a capability from the `Strategy` entries when the preparedness answer does not state it (Section 6.4.1): CS5 describes its preparedness in a single sentence, so its awareness,
  detectability, representation and understanding are credited from its strategy entries, and CS17, which left the preparedness field empty, is credited with mitigation from its strategy.
  Strategy entries never override an explicit negative answer: CS4, whose preparedness answer states that the uncertainty cannot be modeled, is not credited with representation.
  These are the only cases of Table 8 that the label-based parse does not list.
- **The source and mechanism lists of Sections 6.2.2 and 6.2.3 and Tables 7, 9, 10 and 11** are analyst readings of the exemplars. The assignments are an input (`analyst_assignments.py`); the report shows the text that supports each assigned case.
- Supporting excerpts are located by keyword search, so they show what the verbatim text supports and do not replace the qualitative reading in the paper; an assigned case without an excerpt is flagged in the report.

## Limitations
The exemplars are purposively sampled contributor descriptions, so frequencies describe the catalogue and not the wider population of systems (Section 7).
Several fields were answered in free text with varying detail, and the rule-based coders are deliberately conservative.
