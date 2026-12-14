# evidence for ci-merge-queue

| source | what it reports | grade |
|---|---|---|
| [jonathan muszkat, selenios](https://me.jonymusky.com/blog/merge-queue-ai-ci-tax) | updates accounted for 51% of a pull request's ci minutes. in the first week with the queue, keeping current cost 6% more for pull requests open under 4 hours and 22% less for those open 4 to 24 hours. | A |

these are the team's own measurements. the comparison includes remaining
branch updates and queue work. it does not predict another team's costs.

## behavior

- [managing a merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue)
  describes required checks, group revisions and regrouping after failures.
- [events that trigger workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#merge_group)
  distinguishes the merge group event from a pull request and lists its activity type.
