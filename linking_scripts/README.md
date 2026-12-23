# Linking scripts

Copies of scripts and files, written by the modelling teams, that link one TRANSIENCE model to another. Only those that
are **not yet published in a team's own repository** are kept here; they are removed once the team publishes them.

| Folder | Contents | Links |
|---|---|---|
| [`eu-mfa/`](eu-mfa/PROVENANCE.md) | R scripts and settings that prepare OPEN-GEM and REMIND-MFA results as EU-MFA input | B02, B06 |
| [`open-prom/`](open-prom/PROVENANCE.md) | Reporting template that OPEN-PROM asks the industrial models to follow (an Excel file, not a script) | L01, L02 |

The `PROVENANCE.md` in each folder gives the origin, licence and any changes made to the files.

## Where are the other linking scripts?

Most linking scripts are in the modelling teams' own repositories. To find the one for a link, look at the column
**Existing code / location** in:

- [`docs/baseline_links_steel.csv`](../docs/baseline_links_steel.csv): links of the baseline (B01–B14)
- [`docs/feedback_links_steel.csv`](../docs/feedback_links_steel.csv): feedback links (L01, L02), not active in the baseline

The repository addresses, branches and commits are in [`contracts/repo_pins.csv`](../contracts/repo_pins.csv). The
[contracts](../contracts/README.md) describe the files and variables that each link exchanges.
