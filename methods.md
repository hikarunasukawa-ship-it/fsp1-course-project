# Materials and Methods

## Workflow overview

```{figure} figures/Figure0_FSP1_workflow.png
:name: fig-workflow
:alt: FSP1 analysis workflow linking reference selection and variant filtering to callability, candidate substitutions, the opportunity test, and supporting structural and prediction analyses.

Analysis workflow. Reference correspondence and verified population variants feed
an opportunity-model comparison at eligible residues. Functional residue sets are
defined independently from published experiments. Structure and computational
predictions provide complementary interpretation. The diagram summarizes the full
project; the executable notebook starts from saved regional and cached inputs.
```

{download}`Enlarge workflow (SVG) <figures/Figure0_FSP1_workflow.svg>` ·
{download}`Download workflow (PDF) <figures/Figure0_FSP1_workflow.pdf>`

## Data sources and reference correspondence

Population variants were obtained from the saved gnomAD v4.1 exome VCF for the
*AIFM2* region. The gnomAD release provides all-sites allele-number information,
including positions without observed non-reference variation
{ref}`4 <ref-4>`. FSP1 was represented by UniProt Q9BRQ8 (373 amino acids)
and MANE Select transcript ENST00000307864.3 on GRCh38. MANE establishes matched
representative RefSeq and Ensembl transcript annotations
{ref}`5 <ref-5>`.

The saved CDS contained 1,122 bases including the terminal stop codon. Its
translation was compared with Q9BRQ8. The 1,119 protein-coding bases were mapped
to genomic coordinates using the saved Ensembl mapping response, with reverse-strand
complementation. The historical transcript-comparison input was retained as
provenance; this execution did not acquire or align every transcript anew.

## Variant filtering and counting units

The regional VCF was originally extracted using bcftools. Python retained PASS
SNVs with single A/C/G/T REF and ALT alleles and valid integer counts satisfying
0 < AC <= AN. Existing VEP annotations were parsed using the field definitions
in the VCF header. Missense consequences were selected for the chosen transcript.
Each reference amino acid and translated alternate codon was verified. A separate
set comparison considered missense consequences in any annotated *AIFM2*
transcript.

Three quantities were distinguished: genomic SNV types; distinct amino acid
substitutions, defined by position/reference/alternate amino acid; and positions
with at least one substitution. Different DNA routes yielding the same amino acid
substitution were collapsed. AC is an allele-copy count, not necessarily a count
of people; the primary statistic was substitution types rather than frequency.

## Functional residue definition

The primary set comprised G2, D41, N49, V82, E156, H174, D285, Y296, and F360,
selected from direct human residue-substitution experiments independently of
population counts {ref}`1 <ref-1>`, {ref}`2 <ref-2>`,
{ref}`3 <ref-3>`. It was not intended as an exhaustive literature catalogue.
The stricter sensitivity set excluded V82 and H174, whose evidence included
altered kinetic parameters. Other eligible positions were not assumed to be
nonfunctional. The complete curated evidence is available as
{download}`a residue evidence table <tables/literature_evidence.tsv>`.

## Callability and candidate substitutions

All-sites AN values were available for every protein-coding base. Each codon's
minimum AN was used, requiring all three bases to reach the chosen threshold.
The initiator codon was excluded to separate start-loss interpretation from
ordinary missense analysis. The primary threshold was 90%; 80% and 95% were
examined for sensitivity.

The historical normalization constant was 1,461,894, giving a 90% cutoff of
1,315,705. The maximum in the saved coding-site extract was 1,461,890. The original
constant was preserved and membership was checked using both denominators; the
eligible sets were identical at all three thresholds. The original constant's
source remains a documentation limitation and is not described as the maximum
of the coding-site extract.

Each coding base was replaced by each of the other three bases and its codon
translated. Synonymous, missense, and stop-gained outcomes were classified.
Distinct single-base-accessible missense amino acid changes were then enumerated
within eligible positions.

## Opportunity model, exact test, and sensitivity analyses

Let N be the total candidate substitution types, M the candidates at the selected
functional positions, and K the observed total. Uniform sampling of K distinct
candidates without replacement gives the expected functional count:

$$ E = K\frac{M}{N}. $$

The observed functional count was compared with a hypergeometric null
distribution using a one-sided lower-tail exact test. Each case also used 10,000
simulations, with fixed base seed 20261203 and the archived case-specific offsets.
The Monte Carlo estimate used a plus-one correction. A nominal threshold of
0.05 was used to describe depletion; sensitivity cases were diagnostic variations
of the analysis rather than independent biological replications.

The 12 combinations used AN 80/90/95%, primary9/strict7 definitions, and minimum
supporting SNV AC 1/2. In the AC >= 2 analysis, an amino acid change was retained
only if at least one supporting SNV had AC >= 2. Counts from different DNA routes
were not pooled. The model does not incorporate sequence-context mutation rates
or weight an amino acid change by its number of DNA routes.

## Functional predictions and structural mapping

SIFT and PolyPhen-2 annotations were originally obtained through Ensembl VEP REST
and were re-extracted from cached responses. Assembly, genomic allele, transcript,
position, and amino acid change were verified before accepting the predictions.
These tools provide predictions rather than experimentally measured functions
{ref}`7 <ref-7>`.

Experimental coordinates from PDB 8WIK, chain A, were checked against the reference
sequence {ref}`6 <ref-6>`. Minimum distances were measured between
non-hydrogen atoms of selected residues and deposited 6FA or NAD atoms, without
symmetry expansion. Plot markers represent C-alpha positions, while distance
measurements use all included heavy atoms. Ligand connections are a visualization
heuristic. Geometric proximity alone does not establish an interaction.

## Reproducibility and execution

The notebook was executed on HCC OnDemand with Python 3.9.23, NumPy 2.0.2, and
Matplotlib 3.9.4 (run `run_20261214T001011_01367838`, UTC timestamp). All 16 code
cells completed without recorded errors. Twelve numerical tables and the
transcript-comparison text matched the archived results, allowing small floating-point
tolerance. New runs use separate output directories and record hashes and versions.

The reproducible scope begins with saved regional and cached inputs. Original
whole-chromosome downloading, bcftools regional extraction, extraction from the
large all-sites file, and literature curation are not rerun. These boundaries
are documented rather than treated as newly reproduced acquisition steps.

The instructor-designated shared project directory is:
`/mnt/nrdstor/glu4class/shared/hikaru2003/FSP1_project_final/FSP1_Notebook_Submission`.

The {download}`HCC-executed notebook <notebooks/FSP1_analysis_HCC.ipynb>`
demonstrates the analysis; the
{download}`complete reproduction package <downloads/FSP1_Notebook_Submission.zip>`
provides the saved inputs and supporting scripts. Figures 1–2 were regenerated
in Python from the archived R plotting logic. Figure 4 uses the reviewed callout
layout without changing coordinates or results.
