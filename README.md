# string-evidence-check

STRING gives one confidence score to each link between two proteins. The score joins seven kinds of evidence. This small script says which kind a high-confidence link cannot lose.

    python evidence_check.py 4932.protein.links.detailed.v12.0.txt.gz 700

It works in two steps:

1. Rebuild the combined score from the seven scores, with the method STRING documents, to be sure the file is read correctly.
2. Remove one kind of evidence at a time and count the links that fall under the threshold.

## Result on STRING v12.0

| | Yeast (4932) | E. coli K-12 (511145) |
|---|---|---|
| Protein pairs | 1,412,421 | 492,380 |
| Largest gap between rebuilt and published score (out of 1000) | 2 | 2 |
| Links at 700 or more | 104,188 | 32,244 |
| Fall under 700 without experiments | 36.0 % | 8.9 % |
| Fall under 700 without text mining | 27.4 % | 32.2 % |
| Fall under 700 without co-expression | 17.2 % | 15.2 % |
| Fall under 700 without curated databases | 10.1 % | 16.5 % |
| Fall under 700 without co-occurrence | 0.1 % | 9.6 % |
| Fall under 700 without neighbourhood | 0.5 % | 5.7 % |
| Fall under 700 without fusion | 0.4 % | 2.3 % |
| Cannot lose at least one kind | 69.7 % | 71.4 % |

## How to use it

Before a study, a user can see how much of the network would change if one kind of evidence was left out, and read the names of these links. Before a new release, the same table on the old and new files shows if one kind of evidence has taken more weight.

## Limits

- "Cannot lose" is about the threshold, not about truth. A link at 705 falls easily, a link at 950 does not. The script does not say that a link is wrong.
- The published scores are rounded, so the rebuilt score can be 1 or 2 points away.
- Scores transferred from other species are already mixed inside each kind; the script does not separate them.
- Two species, one version.

Data: STRING v12.0, https://string-db.org, licence CC BY 4.0. The data files are not copied here.
Tests: `python -m pytest -q` (4 tests).
