# Introduction

## Biological background

Ferroptosis involves excessive oxidation of membrane lipids. FSP1 provides
protection alongside the GPX4 pathway by supporting the reduction of coenzyme Q,
which can interrupt lipid radical propagation. Human-cell experiments established
FSP1 as a ferroptosis resistance factor {ref}`[1] <ref-1>`.

Experiments in human FSP1 show how substitutions can affect different steps in
this protective pathway. G2A impaired membrane recruitment, while E156A impaired
coenzyme Q1 reduction {ref}`[1] <ref-1>`. V82A and H174A altered NADH kinetics,
and Y296A and F360A reduced oxidoreductase activity {ref}`[2] <ref-2>`.
D41A, N49A and D285N impaired binding of flavin adenine dinucleotide (FAD)
and reduced protein stability {ref}`[3] <ref-3>`. These experiments motivated
the choice of nine sites for comparison with human population data.

## Study problem and hypothesis

A functional effect measured in an experiment and a pattern of population
variation are different kinds of evidence. A substitution that changes protein
function need not always be removed from the human population. Conversely,
population absence alone cannot demonstrate that a position is essential.

The hypothesis was that a selected group of experimentally supported functional
residues would carry fewer observed missense amino acid substitution types than
expected under a within-protein opportunity model. The comparison accounts for
the number of different substitutions accessible through a single-nucleotide
change and restricts analysis to sufficiently assessed coding positions.

## Objectives and contribution

The objectives were to verify transcript and amino acid correspondence; map
population substitutions; compare a literature-defined functional set with other
eligible positions; and examine individual variants using predictions and
experimental structure. The implementation connects genomic records to protein
positions and makes each counting unit explicit. It is an exploratory analysis
of selected sites rather than a calibrated, genome-wide constraint estimate.
