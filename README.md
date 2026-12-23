# Student Marks Entry Testing

A demo repository for testing [PipelineMap](https://ci-cd-bagf.onrender.com/):
a small student marks entry app (total, percentage, grade) with
intentionally weak **workflow configuration** for a static security scan.

> Safety: no real secret, no real result publishing. The publish workflow
> only prints a fixed message and targets a self-hosted runner label.
> Do not run it, and never add a real credential or real student data.
> PipelineMap reads configuration and secret **names** only — never values.

## 1. Create the GitHub repository

1. Create a new **private** repository named `student-marks-entry-testing`.
2. Upload **the contents of this folder** to the repository root and commit
   to `main`, so `.github/workflows/publish-results.yml` and
   `.github/workflows/ci.yml` are at the top level.

   Or with Git:

   ```bash
   git init
   git add .
   git commit -m "Add student marks entry testing demo"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/student-marks-entry-testing.git
   git push -u origin main
   ```

3. Optional: create a second branch named `feature-grades`.
4. Leave `main` **without branch protection** for the demo (finding R06).
5. **Settings → Actions → General → Workflow permissions**: choose
   **Read repository contents permission** (read-only default), so the CI
   workflow shows only the implicit-permissions finding R02.

## 2. Add the dummy secret and environment

1. **Settings → Secrets and variables → Actions → New repository secret**
   - Name: `RESULT_PORTAL_KEY`
   - Value: `dummy-not-a-real-key`
2. **Settings → Environments → New environment**
   - Name: `examination`
   - Leave **required reviewers** and **deployment branch restrictions**
     unset for the demo findings R05 and R11.

Note: environment protection metadata for private repositories can be
limited on some GitHub plans. If PipelineMap cannot read it, Coverage will
show it as unavailable and you may see R12 instead of R05/R11. Missing
evidence is reported as unknown — that is correct behaviour.

## 3. Optional: collaborators for attack paths

Conditional paths start from a **non-admin Write collaborator** who can
manually dispatch the publish workflow. The owner is an admin, so with
owner only the live scan may show **0 paths** with the same findings.

To reproduce 3 paths, add a second account you control with **Write**
access (Settings → Collaborators). Remove it after the demo.

## 4. Scan it in PipelineMap

1. Open https://ci-cd-bagf.onrender.com/ and choose **GitHub repository**.
2. Paste `https://github.com/YOUR-USERNAME/student-marks-entry-testing`.
3. Use a fine-grained token limited to **only this repository**, read-only
   (Contents and Metadata; add Actions, Environments and Secrets read if
   offered). Tick the authorization checkbox and click
   **Analyze repository**.
4. Revoke the token after the demo. Never commit or share it.

## 5. Expected results

Verified with PipelineMap's own engine using this exact source:

| Rule | Severity | Why it appears here |
|---|---|---|
| R09 | High | Publish job has `contents: write` and `issues: write` |
| R05 | High | `examination` environment has no visible protection rules |
| R02 | Medium | `ci.yml` declares no token permissions |
| R03 | Medium | `actions/checkout@v4` is tag-pinned |
| R03 | Medium | `actions/setup-python@v5` is tag-pinned |
| R06 | Medium | Default branch `main` is not marked protected |
| R07 | Medium | Publish job uses a self-hosted runner |
| R11 | Medium | No deployment branch restriction is visible |
| R13 | Medium | `docker://python:3.12-slim` is not digest-pinned |

- Workflows analyzed: **2**
- Findings: **9** (2 High, 7 Medium)
- Heuristic audit priority: **59/100** = 2 × 12 + 7 × 5
  (prioritization only — not CVSS, not an exploit probability)
- Conditional paths: **3** with a non-admin Write collaborator
  (to the write permission, the `RESULT_PORTAL_KEY` reference, and the
  `examination` environment); possibly **0** with owner only
- Graph with reader + writer collaborators and two branches:
  **16 nodes, 18 edges** (live counts can vary with visible metadata;
  check the Evidence coverage tab)

## Project layout

```text
.github/workflows/publish-results.yml  Weak publish configuration (test target)
.github/workflows/ci.yml               CI checks with implicit permissions
src/marks.py                           Total, percentage and grade helper
tests/test_marks.py                    Unit tests for marks logic
README.md                              Setup and expected results
```
