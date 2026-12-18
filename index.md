# Title Page

:::{div} title-card
## Human FSP1 Missense Variation at Experimentally Supported Functional Residues

Hikaru Nasukawa

Graduate student, Shizuoka University, Japan  
Graduate Exchange Student, University of Nebraska at Omaha, USA

Bioinformatics for Biologists · Course Project  
13 December 2026
:::

This study integrates human population variation, published residue-level
experiments, a codon-based substitution opportunity model, computational effect
predictions, and experimental protein coordinates. The main question is whether
selected functional FSP1 residues carry fewer missense substitution types than
expected under the specified model.

**Main finding:** the selected residues carried 12 observed substitutions versus
12.136 expected (O/E 0.989; one-sided exact *p* = 0.559). This analysis did not
detect depletion and does not establish neutral evolution or absence of selection.

Read the [Abstract](abstract.md), [Materials and Methods](methods.md),
[Results](results.md), or [Discussion and Conclusions](discussion.md).

## Analysis and reproducibility files

- {download}`HCC-executed analysis notebook <notebooks/FSP1_analysis_HCC.ipynb>`
- {download}`Complete cached-input reproduction package <downloads/FSP1_Notebook_Submission.zip>`
- {download}`Numerical validation table <tables/validation_report.tsv>`

The linked HCC notebook was executed with Python 3.9.23, NumPy 2.0.2, and
Matplotlib 3.9.4. All 16 code cells completed and all 13 table/text checks passed.
The separate reproduction package includes a clean executable notebook, inputs,
original scripts, historical results, and preparation-environment outputs. Its
bundled preparation execution is distinct from the HCC execution linked above.

