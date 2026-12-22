# Russian Author Recognition Test (ART)

The Author Recognition Test estimates print exposure from recognition of authors’ names. Participants mark names they recognise in a list that also contains non-author foils. Selecting a foil is a false alarm.

A test written for English-speaking readers cannot simply be translated, because the names people encounter depend on their literary environment. The Russian adaptation therefore used a new list of authors and plausible foils. The 2023 publication selected a 67-name version from that work ([Chernova & Bakhturina, 2023](https://doi.org/10.21638/spbu09.2023.412)).

This repository reports a later psychometric reanalysis of the Russian instrument. It asks whether recognition can be summarised by one dimension, how precisely the test measures readers at different levels of exposure, and how conventional scoring compares with item response theory (IRT).

**[Open the interactive research report](https://bakhturinapolina.github.io/russian-author-recognition-test-portfolio/)**

## Research background

Recognition is treated as a proxy for exposure to print, not as a count of books read. Moore and Gordon (2015) showed that IRT can describe English ART items by difficulty and discrimination ([doi:10.3758/s13428-014-0534-3](https://doi.org/10.3758/s13428-014-0534-3)). The Russian reanalysis applies the same modelling logic to the local item pool.

The conventional score is hits minus false alarms. The IRT analysis uses the pattern of author endorsements to estimate a latent recognition score, θ, with a two-parameter logistic (2PL) model.

## Data and study design

The 2020 pretest was collected from 14 January to 5 February 2020. The local source file contains 1,035 records. After response-quality screening, 1,010 records remained. Nine records with invalid numeric ages and 93 underage records were then excluded, leaving 908 adults. Descriptive analyses use those 908 adults, 98 author names and 104 foils. Calibration uses the 688 adults who selected at most five foils. Fixed item parameters are then applied to all 908 adults.

The published 2023 study analysed an 800-record extract from the same 2020 collection and retained 723 adults. All 800 records in that extract are present in the 1,035-record reanalysis source.

The published 2023 instrument contains 67 author names. The current reanalysis uses the screened pretest pool of 98 authors and 104 foils. These are related stages of the same adaptation: the 67-name form was selected from the larger author pool, and the reanalysis reports the full screened pool.

A later ART and PISA collection was carried out in 2022. Those records are not part of the current IRT reanalysis.

The pretest list contained 213 names (105 authors and 108 foils). After item screening, the reanalysis list contained 202 names.

See [study design and sample lineage](docs/study-design.md).

## Analytical approach

1. **Data preparation and screening.** Source exports are cleaned, item keys are aligned, and participants with extreme response patterns are removed before the adult sample is defined.
2. **Exploratory and item-level analysis.** Score distributions, foil rates, and author recognition rates are summarised for the 908 adults.
3. **Test structure.** Item statistics and factor analyses assess whether recognition can be summarised by a single dimension. Current evidence supports a dominant factor, with residual misfit. Full-sample dimensionality remains open.
4. **Item calibration.** A 2PL model estimates difficulty and discrimination for each of the 98 authors in the 688-person calibration sample.
5. **Reader scoring.** Those item parameters stay fixed when scoring all 908 adults, placing participants on a common scale. Demographic comparisons in the report are descriptive and unadjusted.

Exploratory group differences are not confirmatory findings.

## Repository structure

```
README.md
CITATION.cff
docs/index.html                 Interactive research report
docs/                           Study design and calibration notes
reports/                        Aggregate inputs used by the research report
results/                        Public item-level descriptive tables and figures
archive/                        Earlier analysis packages
scripts/                        Screening, EDA, dimensionality, IRT and scoring scripts
data/                           Public author and foil item keys
```

Participant-level files are kept locally and are not part of the public tree.

## Reproducibility and data availability

The public repository includes code for participant screening, exploratory analysis, dimensionality assessment, IRT calibration, and reader scoring, together with item-level aggregates and model summaries. The interactive report presents the results of these analyses.

Repeating cleaning, calibration or scoring requires restricted participant responses and the Python and R environments. The public materials support inspection of the reported aggregates and reconstruction of the item curves from the published 2PL parameters. They do not support a full reproduction of the original participant-level analysis.

Participant-level data are not distributed.

## Publications and references

- Chernova, D. A., & Bakhturina, P. V. (2023). Method of print exposure assessment: Application in psycholinguistics and adaptation for the Russian language. *Vestnik of Saint Petersburg University. Language and Literature, 20*(4), 872–887. https://doi.org/10.21638/spbu09.2023.412
- Moore, M., & Gordon, P. C. (2015). Reading ability and print exposure: Item response theory analysis of the Author Recognition Test. *Behavior Research Methods, 47*, 1095–1109. https://doi.org/10.3758/s13428-014-0534-3
- Published 67-name instrument: described in the 2023 publication, https://doi.org/10.21638/spbu09.2023.412. The OSF download cited in that article is no longer available.

The original Moore and Gordon instrument and third-party articles are cited here. They are not redistributed as source files. The public repository includes the 98-author and 104-foil item keys and the corresponding item-level tables used in the reanalysis.

Researchers using the Russian Author Recognition Test or its item lists should cite the 2023 publication. DOI: [https://doi.org/10.21638/spbu09.2023.412](https://doi.org/10.21638/spbu09.2023.412).

## Citation

Please cite this repository when using its software, and cite the 2023 adaptation separately. See [CITATION.cff](CITATION.cff).

## Documentation

- [Study design and sample lineage](docs/study-design.md)
- [Fixed calibration and scoring checks](docs/FIXED_CALIBRATION_AND_RELEASE_AUDIT.md)
- [Analysis stages](scripts/ANALYSIS_STAGE_NOTEBOOK_MAP.md)
