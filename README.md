# Evidence grid, independent chartings and agreement analysis

Supporting data for the review:

**Specialized pro-resolving mediators and macrophage immunometabolism in surgical
wound repair: a step-by-step evidence map and research agenda**
Ahmed Shaban Abdel Monsef, Ala M. Aljehani
Department of Anatomy and Physiology / Department of Pathology, College of Medicine,
Imam Mohammad Ibn Saud Islamic University (IMSIU), Riyadh, Saudi Arabia

These files let a reader recompute every agreement figure reported in the article and
inspect every scoring decision behind Table 2 and Figure 3.

## What the data are

Twenty-three published studies were scored against five steps of a causal chain
(SPM exposure, receptor engagement, macrophage metabolic flux, efferocytosis,
wound-level outcome), giving a grid of 115 cells. Each cell is one of:

| score  | meaning                                                   |
|--------|-----------------------------------------------------------|
| filled | the step is directly demonstrated in that study            |
| open   | partial or indirect evidence for the step                  |
| dash   | the step was not assessed in that study                    |

The grid was charted twice, independently. Agreement between the two chartings is
reported in the article; all fifteen disagreements were then resolved against the
primary papers, and the resolved scores are what Table 2 and Figure 3 show.

## Files

| file | what it holds |
|------|----------------|
| `A_original_charting.csv`        | first charting of all 115 cells, with qualifiers |
| `B_second_charting.csv`          | second, independent charting of the same 115 cells, with the second rater's notes |
| `C_disagreements_resolved.csv`   | the 15 cells where the two chartings differed, the evidence checked in each case, and the resolved score with its reason |
| `D_agreement_script.py`          | computes observed agreement, Cohen's kappa with a 95% confidence interval, and PABAK, overall and for the metabolic flux column alone |
| `E_scoring_definitions.txt`      | the scoring rules given to the second rater before charting, including the operational definition of metabolic flux |
| `F_agreement_output.txt`         | the output of `D_agreement_script.py` as reported in the article |
| `G_cell_by_cell_comparison.csv`  | all 115 cells side by side: first charting, second charting, whether they agree, and the resolved score |

## Reproducing the agreement figures

Python 3.9 or later, standard library only — no packages to install.

```
python3 D_agreement_script.py B_second_charting.csv
```

The figures printed should match `F_agreement_output.txt` and the values in the
article: 87.0% agreement over 115 cells (Cohen's kappa 0.787, 95% CI 0.686–0.887,
PABAK 0.804), and 78.3% over the 23 cells of the metabolic flux column
(kappa 0.606, 95% CI 0.301–0.912).

## Note on the reference numbers

The `Ref` column gives each study's reference number **in the published article**.
Earlier drafts used a different numbering; the numbers here have been brought into
line with the final reference list. Version 2 of this deposit corrects five of them
(Dardenne 40, Sansbury 41, Birkl 42, Reis 43, Hong 49) and fills the `Resolved_score`
column of `G_cell_by_cell_comparison.csv`, which was left empty in version 1.

## How the chartings were produced

The first charting was made by the first author from the full texts. The second
charting was made by the second author with the assistance of a large language model
(Google Gemini) reading the same 23 full-text PDFs, after which she verified by hand,
against the primary papers, every cell where the two chartings disagreed and the whole
of the metabolic flux column. The remaining 92 agreeing cells were not individually
re-verified by hand. This is stated in the article, and it bounds what the agreement
figures establish: a cell charted wrongly in the same direction by both would appear
here as agreement.

## Licence

CC BY 4.0. Please cite the article.
