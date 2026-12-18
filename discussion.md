# Discussion and Conclusions

## Meaning of the primary result

The selected functional residues carried approximately the number of substitution
types expected under the specified opportunity model. This finding did not support
depletion in the selected set. It does not show that FSP1 evolves neutrally or that
natural selection is absent. A lack of significant depletion is also not a
demonstration of equivalence: the analysis tests a particular lower-tail
departure under explicit assumptions.

Experimental residue evidence and this population statistic answer different
questions. Experiments can establish the effect of a particular replacement in a
defined assay. The population statistic combines all observed replacements at
selected positions, including changes that may preserve activity. Thus, a
functional position need not lack all missense variation. Pooling substitutions
with different effects may reduce the ability to detect depletion of damaging
changes.

## Individual variants and biological interpretation

D285N provides a specific connection between population observation and experimental
evidence concerning FAD-related function and stability {ref}`[3] <ref-3>`.
However, its observation at AC = 2 neither establishes two carriers nor shows that
the variant is clinically pathogenic. The analysis has no linked phenotype or
directly measured ferroptosis response for these observed alleles.

The conflicting Y296F/C predictions illustrate why computational labels should
be interpreted as supporting evidence. Effects can depend on the replacement
and experimental context. E156 and F360 were unobserved in this dataset, but
absence alone does not establish essentiality. Structural distances help organize
these observations spatially without proving causal interactions.

## Limitations and improvements

The nine-residue set is small and selected from three studies rather than an
exhaustive, systematically curated catalogue. Other comparison positions may be
functional. The uniform candidate model accounts for codon accessibility but not
sequence-context mutation rates, DNA-route multiplicity, ancestry differences,
or allele-frequency distributions. It is not a calibrated gnomAD constraint metric.

The saved AN normalization constant differs by four allele copies from the maximum
of the coding-site extract. Eligibility was identical using either denominator,
so this discrepancy did not change the reported comparison. The supplied files do not establish the
upstream origin of the historical denominator.
Reproduction starts from saved regional and cached inputs; the original upstream
acquisition and literature curation are not rerun.

## Future work

Further analysis could use a sequence-context-aware mutation model, a larger
independently defined functional set, and separate consideration of allele
frequency and substitution-specific evidence. D285N and variants with discordant
predictions could be tested for protein abundance, cofactor association,
oxidoreductase activity, and ferroptosis protection in controlled experiments.

## Practical difficulties and lessons

The original workflow was distributed across scripts with fixed paths and saved
intermediate tables. Organizing an executable notebook required explicit input
dependencies, reconstruction of early filtering and codon enumeration, and
separate run directories to preserve historical outputs. Rechecking every
numerical table helped distinguish changes in presentation from changes in data.

The project highlighted the importance of consistent transcript numbering,
distinguishing SNVs from amino acid substitution types, and assessing whether
positions were sufficiently called. It also illustrated why statistical
nonsignificance, computational predictions, and experimental function should be
interpreted separately.

## Summary and conclusions

Do experimentally supported FSP1 sites carry fewer distinct missense substitutions
than expected? Among 2,118 possible single-base missense substitution types at
eligible sites, 56 involved the nine selected residues. Of the 459 observed types,
12 affected these residues, close to the 12.136 expected under uniform sampling
(one-sided exact *p* = 0.559). The analysis detected no depletion across the nine
sites. Individual changes may still impair FSP1 function. Measuring how D285N
affects ferroptosis protection in human cells could connect this population
observation to a specific cellular response.
