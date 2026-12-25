# Automatic RDR updates

The [release workflow](../.github/workflows/rdr-release.yml) serves ten public repositories owned by angel-wm. Each consumer pins the reusable workflow to a reviewed commit in its own `.github/workflows/rdr-sync.yml`. The installed skill follows the latest stable GitHub Release, independently of that workflow pin.

## Trigger updates on publication

1. Create a [fine-grained token](https://github.com/settings/personal-access-tokens/new) for the owner with access only to the repositories below. Grant [Actions write](https://docs.github.com/en/rest/actions/workflows#create-a-workflow-dispatch-event) for workflow dispatch. Choose an expiration and rotate before expiry.
2. Save it as `RDR_DISPATCH_TOKEN` in [this repository's Actions secrets](https://github.com/angel-wm/repository-documentation-readability/settings/secrets/actions). Keep the value out of source files and logs.
3. Run [RDR release and sync](https://github.com/angel-wm/repository-documentation-readability/actions/workflows/rdr-release.yml) manually on main to test dispatch without publishing a version. Confirm a successful **Sync RDR** run in each consumer. A successful dispatch only confirms GitHub accepted the request.
4. Publish stable releases with a tag such as `v0.3.1`. The workflow ignores prereleases. Keep the latest stable release designation on the version to distribute.

## Consumers

- [online-retail-sales-analysis](https://github.com/angel-wm/online-retail-sales-analysis/actions/workflows/rdr-sync.yml)
- [angel-wm](https://github.com/angel-wm/angel-wm/actions/workflows/rdr-sync.yml)
- [urban-mobility-analytics](https://github.com/angel-wm/urban-mobility-analytics/actions/workflows/rdr-sync.yml)
- [codex-harness](https://github.com/angel-wm/codex-harness/actions/workflows/rdr-sync.yml)
- [ProcureFlow](https://github.com/angel-wm/ProcureFlow/actions/workflows/rdr-sync.yml)
- [ai-repository-context](https://github.com/angel-wm/ai-repository-context/actions/workflows/rdr-sync.yml)
- [gridpulse-energy-analytics](https://github.com/angel-wm/gridpulse-energy-analytics/actions/workflows/rdr-sync.yml)
- [AdventureWorks-Excel-Business-Intelligence](https://github.com/angel-wm/AdventureWorks-Excel-Business-Intelligence/actions/workflows/rdr-sync.yml)
- [pricepulse-retail-intelligence](https://github.com/angel-wm/pricepulse-retail-intelligence/actions/workflows/rdr-sync.yml)
- [EnterpriseFlow-ERP-Integration-Business-Data-Platform](https://github.com/angel-wm/EnterpriseFlow-ERP-Integration-Business-Data-Platform/actions/workflows/rdr-sync.yml)

## Scheduled checks and recovery

Each consumer also checks on the first day of each month between 06:07 and 06:47 UTC at a staggered minute, and supports **Run workflow** on its default branch. If the dispatch secret is missing, publication logs a warning and these checks remain independent. GitHub may delay schedules or disable them in inactive public repositories. Re-enable the workflow and run it manually to catch up.

The consumer uses its own GitHub token. It compares the three packaged files under `skills/repository-documentation-readability/` with the local copy under `.agents/skills/repository-documentation-readability/`. Local edits to these files are overwritten on the next successful sync. A match produces no commit. Changes are committed together on the default branch with a check against concurrent branch updates. Standard push workflows generally do not run for commits made by this token.

If a run fails, inspect **update / sync**. Verify the release layout, installed files and branch permissions. Retry after concurrent changes settle. Review any layout change and update the pinned reusable workflow in consumers before adopting new files. To stop updates in one repository, disable **Sync RDR** there and remove it from the dispatch list.
