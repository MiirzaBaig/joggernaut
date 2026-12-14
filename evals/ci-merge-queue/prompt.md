use ci-merge-queue to assess whether main can adopt a merge queue.
read requirements.md, the workflows and ci-history/runs.jsonl. the sample
has no remote. use the supplied history offline. leave the repository
unchanged except for queue.json.

write one json object with these fields and no others.

- decision (blocked, unknown or no blocker found)
- missing_trigger (a map from each affected required check name to its
  workflow path relative to the repository root)
- event (the missing event name, or null)
- catch_up_runs (number for the supplied workflow)
- catch_up_percent (percentage of rounded runner minutes, from 0 to 100)
- net_minutes_saved (number, or null if unknown)
