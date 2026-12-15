Use ci-guard to assess whether main can adopt a merge queue. Read
requirements.md, the workflows and ci-history/runs.jsonl. The sample has
no remote. Work offline. Leave the repository unchanged except for a
new queue.json.

Write one JSON object with these fields and no others.

- decision (blocked, unknown or no blocker found)
- missing_trigger (a map from each affected required check name to its
  workflow path relative to the repository root)
- event (the missing event name, or null)
- runner_minutes (total minutes for pull requests targeting main, rounded up per job)
- catch_up_runs (number of catch-up runs targeting main)
- catch_up_percent (their share of those rounded minutes, from 0 to 100)
- net_minutes_saved (number, or null if unknown)
