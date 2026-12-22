# Scripts

These scripts and notebooks are the public record of the analytical workflow. Participant-level inputs remain private. The public notebooks begin with screening of the 2020 pretest and continue through exploratory, psychometric, and scoring steps.

## Canonical stages

| Stage | Files |
|---|---|
| Participant screening and exclusion checks | `eda/06_participant_level_checks.ipynb`, `eda/07_exclusion_decision_validation.ipynb` |
| Item-level descriptives | `eda/08_item_level_descriptives.ipynb`, `eda/10_export_article_package.py` |
| Demographics | `eda/09_participant_demographics_eda.ipynb` |
| Dimensionality | `dimensionality_analysis/11_dimensionality_unidimensionality_check.ipynb`, `12_export_article_package.R` |
| IRT calibration | `irt_analysis/13_irt_item_calibration.ipynb`, `14_export_article_package.R` |
| Person scoring | `irt_analysis/15_person_scoring.ipynb`, `16_export_article_package.R`, `16_score_full_fixed_calibration.py` |
| Article packages | `article_exports/` |

See [ANALYSIS_STAGE_NOTEBOOK_MAP.md](ANALYSIS_STAGE_NOTEBOOK_MAP.md) for the intended sample at each stage.

Repeating the participant-level steps requires restricted local data. The public repository does not include those response files.
