# LiaScript Feature-Adoption Dataset (March 2026)

This repository contains the dataset underlying the paper

> **Designed but Not Used? A Feature Adoption Analysis of LiaScript Courses**
> S. Zug, A. Dietrich, I. Aubel, M. Lommatzsch, V. Göhler. DELFI 2026.

It captures **author-side feature adoption** across the publicly available
LiaScript course corpus on GitHub (collected 2026-03-13): which LiaScript
features authors *include* in their course sources. Because LiaScript runs
fully client-side and emits no telemetry, this corpus is the only observable
proxy for usage — it reflects what authors write, not how learners engage.

## Files

| File | Rows | Cols | Description |
|------|-----:|-----:|-------------|
| `liascript_courses.csv` | 3,317 | 166 | One row per validated LiaScript course: 44 binary feature flags (+ counts), parsed LiaScript header metadata, repository provenance, and commit history. |
| `liascript_ai_meta.csv` | 3,138 | 10 | AI-assigned education level and related metadata per course (llama3.3:70b classifier). |

Join the two tables on **`pipe:ID`** (unique per course).

```python
import pandas as pd
courses = pd.read_csv("liascript_courses.csv")
meta    = pd.read_csv("liascript_ai_meta.csv")
df = courses.merge(meta, on="pipe:ID", how="left")
```

## Column groups in `liascript_courses.csv`

- **`pipe:*`** — pipeline bookkeeping. `pipe:ID` is the join key;
  `pipe:is_valid_liascript` / `pipe:validation_method` record the two-stage
  (rule-based + LLM) course validation.
- **`repo_*`, `id`, `file_*`, `description`, `topics`, `languages`,
  `default_branch`, `size_kb`, `open_issues_count`** — GitHub provenance
  (public repository metadata).
- **`liaIndi_*`** — heuristic LiaScript indicators used during candidate
  identification.
- **`lia:*`** — values parsed from the LiaScript course header
  (author, title, narrator, imports, license, …).
- **`feature:*`** — the analysed feature space. For each feature there is a
  boolean `feature:has_<x>` flag (used for the adoption rates in the paper)
  and, where meaningful, a `feature:<x>_count`. The 44 tracked features map
  onto the four taxonomy categories (Presentation, Interaction, Reuse,
  Embedding). The regex patterns behind these flags are documented at
  <https://github.com/TUBAF-IFI-ConnectedLecturer/Data_aggregation/blob/main/cl-pipeline/run/pipelines/liascript/docs/LiaScript_Features_Patterns.md>.
- **`commit_count`, `author_count`, `first_commit`, `last_commit`,
  `contributors_list`** — commit-history summary per course.

## Column groups in `liascript_ai_meta.csv`

- **`pipe:ID`** — join key.
- **`ai:education_level`** — one of Primarstufe, Sekundarstufe I,
  Sekundarstufe II, Hochschulbildung, Berufsbildung, Weiterbildung,
  or "Nicht spezifisch". Drives the four-group segmentation
  (Comm-Uni = Hochschulbildung; Comm-School = Primar-/Sekundarstufe).
- **`ai:target_audience`, `ai:keywords_*`, `ai:dewey`, `ai:title`,
  `ai:summary`** — further AI-generated descriptive metadata.
- **`ai:_errors`** — non-empty when the classifier reported an issue.

## Reproducing the headline numbers

Adoption rates in the paper are the mean of the corresponding
`feature:has_*` flag over all 3,317 courses, e.g.:

```python
round(100 * courses["feature:has_narrator"].mean(), 1)  # 58.6  (Narrator)
round(100 * courses["feature:has_math"].mean(), 1)       # 48.0  (Math)
```

Group-level profiles (Table 3) additionally filter by repository context
(Internal / MINT-the-GAP) and by `ai:education_level`.

## Provenance & scope

- Derived from the open-source **ConnectedLecturer** aggregation pipeline:
  <https://github.com/TUBAF-IFI-ConnectedLecturer/Data_aggregation>
- Restricted to **public** GitHub repositories. Courses on other platforms,
  behind authentication, or in private repositories are not captured.
- All fields originate from public repository content and metadata.

## License

The dataset is released under **CC BY 4.0**. When using it, please cite the
DELFI 2026 paper above.
