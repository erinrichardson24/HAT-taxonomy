# Instructor guide (students never need this folder)

All commands run from the repo root. `pip install -r .backend/requirements.txt` first if not in the devcontainer.

## One-time setup
1. Create a free GitHub organization and a **public** repo (branch protection and CODEOWNERS need public, or a paid plan). Push this repo (`git push --all`).
2. Put your handle in `.backend/groups/stages.yaml` (`instructors:`), then `python .backend/scripts/make_codeowners.py`, and commit.
3. Settings > Pages > Source: **GitHub Actions**.
4. Settings > Branches (or Rulesets), protect `main`: require a PR, **2 approvals**, **review from Code Owners**, dismiss stale approvals, require status check **validate**, block force-pushes.
5. Add students as collaborators with **write** access (CODEOWNERS only counts users with write access).
6. Kumu: new map > Import > "Link map to remote JSON" > `https://<org>.github.io/<repo>/kumu.json`.
   `dist/taxonomy.json` at the same address is the input for D3 / poster rendering.
7. Merge the `exemplar-autonomy-allocation` branch via PR (it doubles as a CI test and a model PR), or delete it.

## Each stage
1. Collect preferences into `.backend/groups/students.csv` (git-ignored, so it stays private): `handle,background,prefs1,prefs2,prefs3`, with prefs as `;`-separated ranked group ids (e.g. `1f;1g;1a`).
2. `python .backend/scripts/assign_groups.py N` (optional second argument: a seed; rerun for a different arrangement). Needs students divisible by the number of groups in `stages.yaml`.
3. `python .backend/scripts/make_codeowners.py`, then commit `roster.yaml` and `.github/CODEOWNERS`.
4. Tag the release (`git tag v0.3 && git push --tags`).

Seam reviews (stage 3) need no setup: nodes tagged `seams:` automatically request review from the group whose `seam:` matches.

## Tuning
- Poster limits (label and definition length) are `maxLength` in `.backend/schema/node.schema.json`.
- Dimensions, relation types, node types, and seams are enums in the same file.
- Action versions in `.github/workflows` may need bumping over time.
- Seeded DOIs in the exemplar branch should be spot-checked before the semester.
