# MIC3-adapters

Adapters and I/O contracts that link the seven TRANSIENCE models into MIC3 (Model for European Industry
Circularity and Climate Change Mitigation), plus the tools that keep them in step with the model repositories.
Internal working notes live in `internal_docs/`, which is git-ignored: `internal_docs/status.md` (scope,
decisions taken so far, open questions) and `internal_docs/MIC3_links_D7.3_vs_Excel_findings.xlsx` (findings).
If you have that folder, read `internal_docs/status.md` first; it is the running record of decisions and open items, so update it whenever something is settled.
Open questions to the modelling teams go in `internal_docs/team_questions.md`, not in the contracts.

## Layout

- `contracts/` – one YAML I/O contract per model (`eu-mfa`, `remind-mfa`, `forecast-sites`, `itom`,
  `open-gem`, `open-prom`, `lca-transience`) and `repo_pins.csv` with the commit each contract was written against.
- `tools/clone_repos.sh` – clones all model, linking and platform repos from `repo_pins.csv` into
  `model-repos/` (git-ignored; pinned commits, partial EU-MFA checkout, ~100 MB).
- `tools/check_contracts.py` – checks that every path and column a contract relies on still exists.
- `tools/check_steel_routes.py` – warns if FORECAST-Sites results contain steel routes the LCA converter does not know.
- `docs/baseline_links_steel.csv` – the 14 baseline links (B01–B14) the contracts refer to.
- `docs/feedback_links_steel.csv` – feedback links (L01, L02: FORECAST-Sites and ITOM → OPEN-PROM); documented,
  not active in the baseline. Their code is on unmerged branches with their own pins (`*-industry-link`).
- `scenario_assumption_database/` – common scenario assumptions (D7.4 database): carbon price values, and
  pointers to SSP2 for GDP and population.
- `linking_scripts/<model>/` – the modelling teams' original linking scripts, copied here until they are
  published in the team's own repo (with `PROVENANCE.md`); removed once the team publishes them.
- `run_configs/<model>/<version>/` – configuration files used for MIC3 model runs (e.g. FORECAST-Sites
  `simulation_options` TOML files), copied unchanged from the run outputs; see `run_configs/README.md`.
- `internal_docs/` – internal working notes, local only (git-ignored).

## Rules

- **Never modify the model repositories.** They belong to the modelling teams; clones under
  `model-repos/` are read-only references. Adapters adapt to the models, not the other way round.
  If a model change is unavoidable, propose it to the team (pull request on their repo) or, as a last
  resort, keep a small documented patch here that is applied when the platform image is built.
- **Wrap the teams' existing linking scripts** instead of rewriting them (ITOM interface, `mrprom`,
  `remind-mfa/scripts/map_*.py`, LCA `0_convert_*` converters). Where a script hardcodes paths, stage files
  into a temporary copy of its folder rather than editing it.
- **Branches:** read `main`/`master` of every repo, except `pik-piam/remind-mfa` and
  `fraunhofer-isi/forecast-sites`, which use `transience`,
  and the feedback-link branches of `OPEN-PROM` and `mrprom` (see `repo_pins.csv`).
- **Scope (until changed in `internal_docs/status.md`):** the baseline runs without loops (feedback links are only documented); iron & steel only for
  multi-sector models; carbon price from the scenario assumptions database;
  REMIND-MFA regions per D7.3 (EU = EU27+1); FORECAST-Sites gets production from EU-MFA.
- **Flag ambiguities, don't guess.** Surface design decisions before writing code and confirm them one by
  one; verify structural assumptions against the actual files before reporting them.
- When a contract changes, update the commit pin, rerun the checker, and record any new finding in the
  local findings workbook. Keep internal IDs (findings Fxx, clarifications Cxx) and personal names out of
  committed files; describe the decision itself instead.

## Commands

```bash
tools/clone_repos.sh                     # pinned commits into model-repos/
tools/clone_repos.sh --latest            # latest commit of each pinned branch
tools/clone_repos.sh --full --only transience-eu-mfa   # complete EU-MFA (needed to run it)
python tools/check_contracts.py --pins   # --repos defaults to model-repos/
```

`check_contracts.py` needs Python 3.10+ with `pyyaml` and `openpyxl`.
