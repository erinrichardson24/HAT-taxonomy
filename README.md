# Living HAT Taxonomy

A shared, version-controlled taxonomy of human-autonomy teaming, built by the class.
You work in two places only: **`taxonomy/`** (one small file per concept) and **`sources.yaml`** (the bibliography).

## How to contribute
1. Open this repo in a Codespace (green **Code** button, then **Codespaces**), or edit files directly on github.com.
2. Create a branch, add or edit node files, and push. Checks run automatically and flag problems on the file.
3. Open a pull request and fill in the template. Classmates review; merge needs 2 approvals, including one from the group that owns the folder.
4. Disagree? Say so in the review. If it stays unresolved, merge as `status: contested` and record the `disagreement`.

## A node file
Save as `taxonomy/<folder>/<id>.yaml`. The file name must equal the `id`.

```yaml
id: levels-of-automation          # stable slug; never rename (deprecate instead)
label: Levels of automation       # display name, max 40 characters
type: category                    # dimension | category | construct | metric | case
parent_id: autonomy-allocation    # omit for dimensions
status: provisional               # proposed | provisional | stable | contested | deprecated
definition: >-
  Operational definition. Say what is in and what is out.
aliases: [LOA]                    # optional
sources: [parasuraman-2000]       # keys from sources.yaml; required unless status is proposed
source_definitions:               # optional: where sources define the term differently
  - {source: parasuraman-2000, definition: How this source defines it.}
relations:                        # optional: influences | measured_by | conflicts_with | equivalent_to | classified_as
  - {type: influences, target: situation-awareness}
seams: [vocabulary]               # optional: flag overlap areas for integration groups
```

Contested nodes also need `disagreement`; deprecated nodes need `deprecated_by`; cases need `fit_notes` and a `classified_as` relation.

## A source
Add to `sources.yaml`. Keep the citation in double quotes (a colon would otherwise break the file).

```yaml
lee-see-2004:
  citation: "Lee, J. D., & See, K. A. (2004). Trust in automation: Designing for appropriate reliance. Human Factors, 46(1), 50-80."
  doi: 10.1518/hfes.46.1.50_30392   # no https://doi.org/ prefix
```

## Rules of thumb
- **One concept per file, one home per concept.** Link from elsewhere with `relations`; do not duplicate.
- **Hierarchy is `parent_id`.** Folders only say which group reviews a file.
- **Never delete.** Set `status: deprecated` and `deprecated_by`.
- **Sources need a DOI** when one exists. Otherwise give an `isbn`, `url`, or `no_identifier_reason`.
- **Hunt for counterexamples.** A real system or study that fits badly is a `case`, and it is valuable.
