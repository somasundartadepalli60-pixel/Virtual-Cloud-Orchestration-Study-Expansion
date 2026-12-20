# Virtual Cloud Orchestrator

> **Standalone refactored edition:** Shared files required by this project are bundled locally. Original tests have been consolidated into reusable assertions and scenario manifests. This is an expansion checkpoint, not a 5,000 application LOC release.

Local educational simulation of virtual cloud infrastructure. No cloud account, API key or third-party Python package is needed. Requires Python 3.10+.

## Run

```sh
python app.py
```

Open http://127.0.0.1:8000. Do not open HTML directly. Stop with Ctrl+C.

## Features

Configure host count, replica slots, initial deployment size, throughput, failure/recovery probabilities, workload shape, placement policy, seed and budget. Compare fixed and elastic strategies, inspect host placement by tick, review failure events and export CSV or JSON. Experiment history is stored in SQLite and isolated by anonymous session cookie.

## Model

Each tick updates host health, generates demand, adjusts desired replica count when autoscaling is enabled, and places replicas on healthy hosts. Spread balances counts; pack fills hosts first. Requests exceeding modeled capacity are dropped. Costs are arbitrary units per host and running replica per tick, not real cloud prices. Service rate is served/demand, not measured uptime. Budget is advisory; it does not halt deployment. Placement is recomputed each tick without migration delays. Hosts are billed even when failed. No real VMs, networking, storage or Kubernetes resources are provisioned. Pack and spread can yield identical throughput/cost under this simplified homogeneous model.

## Test

```sh
python -m unittest discover -s tests
node --check static/app.js
```

Node is optional for syntax checking only. Compact benchmark manifests can be verified with `python tools/generate_benchmarks.py`. See LOC_REPORT.json for separate physical counts. Generated tests are not unique application features.

## Security and deployment

Loopback-only HTTP server, parameterized SQL, input bounds, origin checks, session isolation, request size limits, CSP and HttpOnly SameSite cookies. This is not a production service; no account authentication, HTTPS, independent penetration testing or full browser rendering verification. Do not expose the server to the internet. Clear browser cookies to start a new anonymous session. Delete the local experiments.sqlite3 file while stopped to reset all history.


## Standalone run
Run `python app.py` from this folder, then open http://127.0.0.1:8000. Run `python -m unittest discover -s tests` to verify the original regression suite.


## Experiment study workbench

Use the new **Study workbench** link on the existing dashboard, or visit
http://127.0.0.1:8000/study after running `python app.py`. The original
simulators, public endpoints and regression scenarios remain in place.

- Select a domain-specific simulation mode and load its working example.
- Edit baseline JSON or add factor levels via JSON Pointer paths.
- Use full-factorial or one-factor-at-a-time studies, with at most 48 runs.
- Evaluate objective thresholds for each run; inspect means, standard
  deviations and approximate intervals by variant and factor.
- Save versioned plans and reports in a separate SQLite file
  (`studies.sqlite3`), run saved plans, write notes and compare reports.
- Replay a run and inspect its original engine output, numeric trace metrics,
  event counts and checksum; export the plan or report as JSON or run data as CSV.
- Assess selected regression objectives against recorded metrics without rerunning.

This study layer is shared intentionally by the eight simulator projects.
Each standalone archive has exactly one copy and its own domain adapter.
The new module uses the standard library. The local session-cookie model
is not user authentication; keep the server bound to loopback. Approximate
intervals and matched-run comparisons are descriptive, not statistical proof.
Tests check the APIs and script syntax, not visual browser rendering or
production security.

The actual physical application LOC, file counts, normalized LOC and exact
six-line duplication measurement are in LOC_REPORT.json. The 5,000-line
target is not yet achieved; no filler or generated scenario data are counted
as application source.
