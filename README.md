# agua-smart-monitor
Regional contaminant limits and alert logic for the Agua Smart Monitor water-quality sensor.
# Agua Smart Monitor · Alerting Rules

Regional contaminant limits and alert logic for the **Agua Smart Monitor**, the in-home and commercial water-quality sensor sold in 10 countries. Firmware calls `smart_monitor.thresholds` to decide when a reading triggers a customer alert in the Agua Portal and mobile app.

> **Work is planned in ClickUp.** Space: *Agua - Product & Engineering* › Folder: *Water Quality Platform* › List: *Smart Monitor*.
> This repository is linked to that Space. Any branch, commit, or pull request that carries a ClickUp task ID appears on that task automatically.

## Certified markets

| Code | Country | Lead (Pb) limit | Source |
|------|---------|-----------------|--------|
| US | United States | 15 ppb | EPA Lead and Copper Rule action level |
| MX | Mexico | 10 µg/L | NOM-127-SSA1-2021 |
| BR | Brazil | 10 µg/L | GM/MS Ordinance 888/2021 |
| IN | India | 10 µg/L | BIS IS 10500:2012 |
| AU | Australia | 10 µg/L | Australian Drinking Water Guidelines |

Customers are warned at **80%** of the local limit. Limits are demo data; Regulatory Affairs confirms them before each release.

## Linking work to ClickUp

Every change starts from a ClickUp task. Use the task ID (for example `AGUA-1004`) everywhere:

| Where | Format | Example |
|-------|--------|---------|
| Branch | `feature/<TASK-ID>-short-name` | `feature/AGUA-1004-lead-limits-eu-uk-ca` |
| Commit message | `<TASK-ID> what changed` | `AGUA-1004 add EU, UK and Canada lead limits` |
| Pull request title | `<TASK-ID> · summary` | `AGUA-1004 · Lead alert thresholds for EU, UK & Canada` |

Tip: open the task in ClickUp, click the **GitHub** icon, and copy the ready-made branch name or `git checkout -b` command.

### What happens automatically

| GitHub event | ClickUp result |
|--------------|----------------|
| Branch with a task ID is created | Task moves to **IN DEVELOPMENT** |
| Pull request opened against `main` | Task moves to **IN REVIEW**, QA Evidence resets to *Not Reviewed* |
| Pull request merged into `main` | Task moves to **READY FOR QA** and Quality Gate Quinn audits the QA evidence |
| Release Approver signs off | A **human** moves the task to READY FOR RELEASE |

Manual override from any commit message: `AGUA-1004[qa in progress]` (no space between the ID and the bracket).

## QA evidence (required on every pull request)

The pull request template asks for six items. Quality Gate Quinn, our ClickUp Super Agent, checks each one when the PR merges and records the verdict on the task:

1. Test plan
2. Build / firmware version
3. Countries verified (must match the task's *Countries* field)
4. Device or simulator used
5. Results (CI run link, screenshots, or logs)
6. Rollback plan

Quinn never approves a release. The task's **Release Approver** does.

## Run the tests

```bash
pip install pytest
pytest -v
```

CI runs the same command on every pull request (`.github/workflows/ci.yml`). The `test` check must pass before merge.

## Repository map

```
smart_monitor/
  regions.json      # limits per certified market
  thresholds.py     # lead_limit_ppb(), should_alert()
tests/              # pytest suite, run by CI
.github/
  workflows/ci.yml            # CI on every PR to main
  pull_request_template.md    # QA evidence checklist
  CODEOWNERS                  # QA reviewer auto-requested
CHANGELOG.md
```
