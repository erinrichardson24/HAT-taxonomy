# ASEN 6519: Living HAT Taxonomy

A shared, version-controlled taxonomy for human-autonomy teaming (HAT).
Built collaboratively by the ASEN 6519 class at CU Aerospace Engineering Sciences in Spring 2027.

Instructor: Prof. Katya Arquilla; TA: Erin Richardson

HAT terms such as *autonomy*, *agency*, and *team* mean different things across aerospace, robotics, computer science, psychology, and human factors. 
Our taxonomy will document the state of the field, capturing both consensus and differences.
We will create a living, structured, evidence-based map of HAT concepts.
Each concept will hold an operational definition, supporting sources, a record of where sources disagree, and cases that challenge it. 
At the end of the semester, we will host a workshop to disseminate our HAT taxonomy to researchers and stakeholders.

## How to contribute
You work in two places only: **`taxonomy/`** (content) and **`sources/`** (the bibliography).
1. Search the repo for your term and its synonyms first. If the concept exists, extend it instead of adding a duplicate.
2. Open this repo in a Codespace (green **Code** button, then **Codespaces**), or edit files in your local IDE or on github.com.
3. Create a branch (suggested name: `<group>/<short-description>`, e.g. `1f/trust-calibration`), add or edit node files, and push. Checks run automatically and flag problems on the file.
4. Open a pull request and fill in the template. Keep it to **one concept per PR** so reviews stay quick. Classmates review; merge needs 2 approvals, including one from the group that owns the folder.
5. Disagree? Say so in the review. If it stays unresolved, merge as `status: contested` and record the `disagreement`.

Working locally? Run `pip install -r .backend/requirements.txt` once, then `python .backend/scripts/validate.py` before you push to see the same checks CI runs.

## Semester plan (provisional)

| Phase | Lecture topics | Group work |
|---|---|---|
| **Kickoff** | What is HAT; what a taxonomy is; how this repo works | Everyone: explore the taxonomy and complete the onboarding PR |
| **1. Foundations** | Humans · Autonomous systems · Supervisory control · HAT constructs · Human-human teaming | 10 topical groups |
| **2. Teams with autonomy and measurement** | Autonomy in team processes · Effects on emergent states · Measuring team dynamics | 10 topical groups |
| **3. Integration** | New constructs · Team composition · Applications | 10 cross-cutting groups  | 
| **Poster** | none | Poster production from the frozen taxonomy |

Between phases, leave unresolved questions as `contested` nodes or GitHub Issues so the next groups can pick them up.

## A node file
Save as `taxonomy/<folder>/<id>.yaml`. The file name must equal the `id`.

```yaml
id: levels-of-automation          # stable slug; never rename (deprecate instead)
label: Levels of automation       # display name, max 40 characters
type: category                    # dimension, category, construct, metric, or case
parent_id: autonomy-allocation    # omit for dimensions
status: provisional               # proposed, provisional, stable, contested, or deprecated
definition: >-
  Operational definition. Say what is in and what is out.
aliases: [LOA]                    # optional
sources: [parasuraman-2000]       # keys from sources/; required unless status is proposed
source_definitions:               # optional: where sources define the term differently
  - {source: parasuraman-2000, definition: How this source defines it.}
relations:                        # optional
  - {type: influences, target: situation-awareness}
seams: [vocabulary]               # optional: flag overlap areas for integration groups
```

### What to put in each field

| Field | Required | What to write |
|---|---|---|
| `id` | always | Lowercase letters, digits, and hyphens (`human-on-the-loop`). Same as the file name. **Never rename**: other nodes point to it. |
| `label` | always | The most common name in the literature, as a singular noun phrase, up to 40 characters. Spell out acronyms here and put them in `aliases`. |
| `type` | always | See *Choosing a type* below. |
| `parent_id` | all except dimensions | The `id` of the most specific existing node that this one is *a kind of*. |
| `status` | always | See *Choosing a status* below. |
| `definition` | always | 20–500 characters. See *Writing a definition* below. |
| `aliases` | optional | Other names for **the same concept**: acronyms, spelling variants, a different field's term. |
| `sources` | unless `proposed` | Source keys (entries in `sources/`) that support this definition or placement. |
| `source_definitions` | optional | One entry per source that defines the term differently, in your own words. |
| `relations` | optional | Links to other nodes. See *Relations* below. |
| `seams` | optional | Overlap areas the integration groups should review. See *Seams* below. |
| `disagreement` | if `contested` | Who disagrees, about what, and why it is unresolved. |
| `deprecated_by` | if `deprecated` | The `id` of the node that replaces this one. |
| `fit_notes` | cases only | What fits, what does not, and what that implies for the taxonomy. |

### Choosing a type

| Type | Use for | Parent | Example |
|---|---|---|---|
| `dimension` | A top-level axis along which HAT systems or teams vary. Seeded by the instructor. To propose a new one, open a GitHub Issue first. | none | `embodiment` |
| `category` | A class, value, or sub-type within a dimension. | the most specific node it is a kind of | `human-on-the-loop` |
| `construct` | An inferred psychological, cognitive, or team-level concept (trust, situation awareness, workload, shared mental models). Each construct lives in **one** place. | `hat-constructs` or another construct | `trust-in-automation` |
| `metric` | A way of measuring something: a scale, task, or behavioral or physiological indicator. | under `performance-metrics` | a questionnaire or task |
| `case` | A specific real system, study, or scenario used to test the taxonomy. | `cases` | `supervised-driving-automation` |

### Choosing a parent
- Use the **"is a kind of" test**: "Human on the loop is a kind of oversight mode." If the sentence sounds wrong, the parent is wrong.
- **Siblings should differ on one basis** (for example, how the human is positioned relative to the loop) and should not overlap.
- If you need more than about four levels, ask whether you have found a new dimension or are splitting hairs.
- Folders only decide which group reviews a file. The hierarchy comes entirely from `parent_id`.

### Writing a definition
1. **Start with what kind of thing it is, then what makes it different:** "A [parent concept] in which [distinguishing feature]."
2. **State the boundary.** Say what is included and excluded.
3. **Be operational.** Where possible, describe what you would observe or measure to decide whether something counts.
4. **Avoid circularity.** Do not reuse the label in the definition, and do not define only by example.
5. **Paraphrase** your sources. Put source-specific wording in `source_definitions`.

Bad: *"Human on the loop is when the human is on the loop."*
Better: *"A mode of oversight in which the autonomy selects and executes actions on its own while a human monitors and can intervene or halt it. Excludes modes that require human approval of each action (see human-in-the-loop)."*

### Choosing a status

| Status | Meaning                                                                                                                                              |
|---|------------------------------------------------------------------------------------------------------------------------------------------------------|
| `proposed` | An idea worth discussing. Definition drafted; no sources needed yet.                                                                                 |
| `provisional` | Backed by at least one source, with an operational definition. Open to challenge.                                                                    |
| `stable` | Reviewed by someone outside the owning group, sources agree (or differences are recorded in `source_definitions`), and no unresolved counterexample. |
| `contested` | People or sources disagree and the class could not resolve it. Record the `disagreement` - this is a useful outcome!                                 |
| `deprecated` | Replaced or merged into another node. Keep the file and set `deprecated_by`.                                                                         |

Checks enforce the source and field requirements. 

### Citing sources
Sources live in `sources/<folder>.yaml`, one file per taxonomy folder (for example, `sources/constructs.yaml` holds papers first cited from `taxonomy/constructs/`). Add your entry to the file matching your folder, then cite its key from nodes in **any** folder. Keep the citation in double quotes.

```yaml
# sources/constructs.yaml (entries in alphabetical order by key)
endsley-1995:
  citation: "Endsley, M. R. (1995). Toward a theory of situation awareness in dynamic systems. Human Factors, 37(1), 32-64."
  doi: 10.1518/001872095779049543   # no https://doi.org/ prefix
lee-see-2004:
  citation: "Lee, J. D., & See, K. A. (2004). Trust in automation: Designing for appropriate reliance. Human Factors, 46(1), 50-80."
  doi: 10.1518/hfes.46.1.50_30392
```

- **Check first.** Search all of `sources/` for the paper (by author) before adding it. Many groups cite the same classics, and each paper should appear **once**, in whichever file got it first. Everyone else just cites the key.
- **Key format:** first author(s) and year, lowercase, hyphenated (`endsley-1995`). Add a letter if two keys collide (`endsley-1995b`).
- **Insert your entry in alphabetical position, not at the end of the file.** Two people adding entries in different places merge cleanly; two people appending at the end conflict.
- **Conflict in a sources file?** Keep both entries. Checks reject duplicate keys, and a second entry with the same DOI as an existing one.
- **Identifier:** a DOI when one exists. Otherwise give an `isbn`, a `url`, or a `no_identifier_reason` (for example, a technical report).
- **Cite only what supports the node:** its definition or its placement. Preferably peer-reviewed work, foundational plus recent.
- **When sources define a term differently, record it.** Add one `source_definitions` entry per source, paraphrased, and tag `seams: [vocabulary]`. The node's own `definition` is the class's working definition; say in your PR why you chose it.

### Relations
Relations link nodes across branches. **Hierarchy is specified by `parent_id`, not by a relation.** Put a relation on the node you are editing, pointing at another node by `id`. The target must exist.

| Relation | Read as | Use between | Do not use for |
|---|---|---|---|
| `influences` | A influences B: a change in A is expected to change B (direction matters). | Constructs, categories, or design choices in different branches. Example: `levels-of-automation` influences `situation-awareness`. | Parent/child links, or associations with no direction or evidence. Cite the supporting source on the node. |
| `measured_by` | A is measured by B. | A construct or category and a `metric` node. | Metrics that merely correlate with A. |
| `conflicts_with` | A and B are rival definitions, accounts, or frameworks that cannot both hold. Symmetric: list it on one node. | Two nodes competing for the same conceptual space. Consider `status: contested` too. | Siblings that simply differ. That is what siblings are. |
| `equivalent_to` | A and B name the same concept in different areas. Symmetric: list it on one node. | Two nodes that must stay separate because they live under different parents or fields. | Nodes that could be one node. Use `aliases` instead, or merge. |
| `classified_as` | This case is an instance of B. | A `case` and the category, construct, or metric it exemplifies. A case may have several. Put poor fits in `fit_notes`. | Anything other than cases. |

### Seams
A seam is an area where several groups' work overlaps or conflicts. Tag a node when it sits on one. Tagging is encouraged! In Phase 3, the matching group is requested as a reviewer automatically.

| Seam | Tag a node when |
|---|---|
| `vocabulary` | A term is used differently across fields or sources (autonomy, agency, team). |
| `team-membership` | The node concerns whether or when an autonomous agent counts as a teammate, or what transfers from human teams. |
| `allocation-control` | The node concerns who does what, who holds authority, or how that changes. |
| `composition` | The node concerns team size, human/agent mix, structure, or roles. |
| `embodiment-communication` | An agent's body or presence interacts with how it communicates, including transparency. |
| `construct-integration` | A core construct (trust, SA, workload, shared mental models) appears in several areas. |
| `emerging-constructs` | A newer construct (explainability, entrainment, investment) might deserve its own node. |
| `measurement-alignment` | A construct and the way it is measured do not clearly match. |
| `application-cases` | The node comes from a real system or application domain. |

### Cases
Cases are the taxonomy's stress test. A good case names a real system or study, lists the nodes it is `classified_as`, and uses `fit_notes` to say what fits and what does not. If a case needs a category that does not exist, that is a gap to flag and fix.

## What the automatic checks do (and do not)
They check **structure, not accuracy**: required fields and allowed values, file name matches `id`, ids and labels are unique, parents and relation targets exist, no parent loops, source keys exist, DOIs are well formed and not duplicated. They also warn about very similar names under different parents.

They cannot tell you whether a definition is right, a parent sensible, or a relation true. 

If a check fails, open **Details** on the failing check in your PR; each message names the file and the problem. Warnings are advisory, but read them for duplicates.

## Reviewing a pull request
On the PR, open **Files changed**, hover a line and click the blue **+** to comment inline, then **Review changes** to approve or request changes. Look for:
- **Placement:** does "X is a kind of parent" hold, and do siblings share one basis of division?
- **Distinctness:** did the author consider the closest existing nodes? Should this be an alias instead?
- **Definition:** operational, with a boundary, not circular?
- **Sources:** do they support the claim, and are they paraphrased accurately?
- **Relations:** right type and right direction?
- **Status:** honest? Disagreements recorded?

## Suggestions for collaborative building
- Maintain only **one concept per file** and **one home per concept**.
- **Link concepts with `relations`; do not duplicate content.**
- **Indicate hierarchy with `parent_id`.** Folders determine which group reviews a file, not hierarchy.
- **Never delete.** Set `status: deprecated` and `deprecated_by`.
- **Hunt for counterexamples.** A real system or study that fits badly is a `case`, and it is valuable.
- **Pull `main` before you branch** and keep PRs small.

## New to Git?
This is a great learning opportunity! A few commands cover everything here (or use the Source Control panel in VS Code):

```
git pull                                    # get the latest main
git switch -c 1f/trust-calibration          # start your branch
git add taxonomy sources                    # stage your changes
git commit -m "Add trust calibration node"  # save your changes locally
git push -u origin 1f/trust-calibration     # then open the PR on github.com
```

| Term | Meaning here |
|---|---|
| clone | Copy the repo to your machine (a Codespace does this for you). |
| fetch / pull | Fetch downloads new work from GitHub; pull fetches and merges it into your current branch. |
| branch | Your own line of work, so `main` stays clean. |
| commit | A saved snapshot with a message. |
| push | Upload your branch to GitHub. |
| pull request | A request to merge your branch into `main`, where review happens. |
| merge conflict | Two branches changed the same lines. Edit the file to keep both changes, then commit. |

Where to learn more:
- [GitHub Skills: Introduction to GitHub](https://skills.github.com) is a free interactive course you can finish in under an hour.
- [Learn Git Branching](https://learngitbranching.js.org) is an interactive, visual tool for branches, merges, and pushes.
- [Pro Git](https://git-scm.com/book/en/v2) is the free official book. Chapters 2 (Git Basics) and 3 (Branching) cover what you need.
- [Atlassian Git tutorials](https://www.atlassian.com/git/tutorials) offer short explainers on fetch, pull, push, and branching workflows.
- [GitHub's Git and GitHub learning resources](https://docs.github.com/get-started/start-your-journey/git-and-github-learning-resources) is a curated list of more courses.
- [What are Codespaces?](https://docs.github.com/en/codespaces/about-codespaces/what-are-codespaces) explains the browser-based editor.
- [Learn X in Y minutes: YAML](https://learnxinyminutes.com/yaml/) covers the file format of node files. Watch your indentation, and quote any text that contains a colon.