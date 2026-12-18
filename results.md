# Results

## Sequence verification and population variation

The selected CDS translated exactly to the 373-residue UniProt reference.
Filtering reduced 6,064 regional records to 2,294 PASS SNVs with valid AC/AN.
The selected transcript carried 481 missense SNVs, all verified against reference
amino acids and translated alternate codons. Including any annotated *AIFM2*
transcript produced the same missense SNV set and added no variants.

Collapsing DNA routes gave 475 distinct amino acid substitution types at 289
of 373 positions (Figure 1). The values 481, 475, and 289 therefore measure
different units; none is a count of variant carriers.

```{figure} figures/Figure1_FSP1_variant_map.png
:name: fig-map
:alt: Number of distinct observed amino acid substitutions at each FSP1 position.

Figure 1. Distribution of distinct observed missense amino acid substitution types
across FSP1. The vertical axis counts substitution types, not frequency or people.
```

```{figure} figures/Figure2_FSP1_pipeline_QC.png
:name: fig-qc
:alt: Filtering counts of 6064, 2294, 481 and 481.

Figure 2. Filtering and sequence-verification counts. The final two stages are
equal because every selected missense SNV passed sequence correspondence checks.
```

## Functional residues and primary opportunity comparison

All nine selected functional residues were eligible under the primary AN90
criterion. Seven had at least one observed substitution; E156 and F360 had none
under the study filters (Table 1). Across the eligible 361 residues, 459 observed
substitution types were compared with 2,118 possible types. Of the possible types,
56 occurred at the selected functional residues.

Table 1. Selected functional residues and substitution counts. A published tested
substitution and an observed substitution at the same residue are not necessarily
the same amino acid change.

| Residue | Tested substitution | Possible types | Observed types | Observed substitutions |
| --- | --- | --- | --- | --- |
| G2 | G2A | 5 | 2 | G2V;G2W |
| D41 | D41A | 7 | 1 | D41N |
| N49 | N49A | 7 | 3 | N49H;N49K;N49S |
| V82 | V82A | 5 | 1 | V82I |
| E156 | E156A | 6 | 0 | None |
| H174 | H174A | 7 | 2 | H174L;H174Y |
| D285 | D285N | 7 | 1 | D285N |
| Y296 | Y296A | 6 | 2 | Y296C;Y296F |
| F360 | F360A | 6 | 0 | None |

The expected functional count was 459 × 56 / 2,118 = 12.136. The observed count
was 12, giving O/E = 0.989 and an exact lower-tail *p* = 0.55911. The simulation
estimate was 0.55954. Thus, the selected set did not show significant depletion
under this model (Figure 3A). The central 95% null range was 6–18 substitutions.

```{figure} figures/Figure3_opportunity_test.png
:name: fig-test
:alt: Primary hypergeometric null distribution and observed-to-expected ratios for sensitivity cases.

Figure 3. Exploratory opportunity-model comparison. A: the observed count and
expected count are nearly coincident. Shading is the central 95% null range,
not an effect confidence interval. B: sensitivity to AN threshold, residue-set
definition, and removal of singleton SNVs. Circles use the primary set and squares
the stricter set; blue indicates AC >= 1 and orange AC >= 2. Candidate substitution
types are sampled uniformly without replacement.
```

## Sensitivity analyses

No sensitivity case detected significant lower-tail depletion. Exact *p* values
ranged from approximately 0.367 to 0.688. At AN95, the eligible functional sets
contained eight or six residues because eligibility is applied after defining
the primary or stricter set (Table 2). These checks assess sensitivity to selected
analysis choices; they do not resolve assumptions shared by all cases.

Table 2. Opportunity-model sensitivity results. Expected counts, O/E ratios,
and exact *p* values are rounded to three decimal places.

| AN % | Set | Min AC | Eligible functional residues | Observed | Expected | O/E | Exact p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 80 | primary9 | 1 | 9 | 12 | 12.152 | 0.987 | 0.557 |
| 80 | strict7 | 1 | 7 | 9 | 9.548 | 0.943 | 0.506 |
| 80 | primary9 | 2 | 9 | 7 | 6.444 | 1.086 | 0.688 |
| 80 | strict7 | 2 | 7 | 5 | 5.063 | 0.987 | 0.604 |
| 90 | primary9 | 1 | 9 | 12 | 12.136 | 0.989 | 0.559 |
| 90 | strict7 | 1 | 7 | 9 | 9.535 | 0.944 | 0.508 |
| 90 | primary9 | 2 | 9 | 7 | 6.451 | 1.085 | 0.686 |
| 90 | strict7 | 2 | 7 | 5 | 5.069 | 0.986 | 0.603 |
| 95 | primary9 | 1 | 8 | 10 | 11.050 | 0.905 | 0.437 |
| 95 | strict7 | 1 | 6 | 7 | 8.450 | 0.828 | 0.367 |
| 95 | primary9 | 2 | 8 | 6 | 5.918 | 1.014 | 0.621 |
| 95 | strict7 | 2 | 6 | 4 | 4.525 | 0.884 | 0.520 |

## Individual variant predictions

All 481 SNVs had matching VEP transcript, position, substitution, and both
prediction scores. D285N was observed with AC = 2 and AF approximately 1.37 × 10⁻⁶;
it matched a substitution tested in the literature. SIFT labeled it deleterious
(0.01) and PolyPhen-2 probably damaging (0.986). These predictions were concordant
with adverse functional effects, but this analysis did not measure activity.

Y296F and Y296C were each observed with AC = 2. SIFT labeled both deleterious,
while PolyPhen-2 labeled both benign. G2V had AF approximately 0.00625. Therefore,
the observed variants differ in frequency as well as their evidence and predictions.

The full {download}`functional-variant prediction table <tables/Table_functional_variant_predictions.tsv>`
and {download}`all-variant prediction table <tables/AIFM2_missense_predictions.tsv>`
are provided for inspection.

## Experimental structure

All 364 modeled residues matched the reference numbering. Eight selected residues
had coordinates; G2 did not. E156 and F360, shown in orange, had no observed
substitutions under the study filters (Figure 4). Minimum heavy-atom distances to
6FA included 2.702 Å for D41, 2.825 Å for N49, and 2.779 Å for D285. These are
geometric measurements in the deposited structure, not new functional assays.

```{figure} figures/Figure4_structure_mapping.png
:name: fig-structure
:alt: Two views of experimental FSP1 coordinates with selected residues labeled using callout lines.

Figure 4. Selected functional residues mapped onto experimental FSP1 structure
8WIK, chain A. The panels show the same coordinates from two views. Blue denotes
observed substitution and orange denotes no observed substitution, not benign
versus damaging effects. Gray lines trace modeled C-alpha positions. Green and
purple show deposited 6FA and NAD, respectively. Ligand connections are a drawing
heuristic. G2 has no modeled coordinates. Proximity alone does not establish
a functional interaction.
```

Complete {download}`structural distances <tables/Table_functional_structure.tsv>`
and {download}`statistical results <tables/AIFM2_opportunity_test.tsv>` are available.
