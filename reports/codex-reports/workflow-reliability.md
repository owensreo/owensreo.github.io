
## Publish validated static dashboards without private briefings · December 15, 2026

Remove retired host requests, direct unsigned commits and public briefing output. Preserve manual and scheduled refreshes plus the Web Vitals source. Verify six routes and require HTTP 404 for the retired JSON. Static assets do not establish live data freshness.

Workflow syntax and staged diff checks passed. GitHub checks and post-merge execution remain separate evidence. Roll back through a reviewed PR while preserving security restrictions.

## Run static Pages publication on GitHub-hosted Ubuntu · December 15, 2026

After repeated checkout proxy failures, move only the dashboard job to GitHub-hosted Ubuntu. Keep the existing source key, Pages environment and public route checks. Verify removal after deployment.

Workflow syntax and staged diff checks passed. GitHub checks and post-merge execution remain separate evidence. Roll back through a reviewed PR while preserving security restrictions.

## Skip unchanged hourly dashboard publications · December 15, 2026

Check the assembled site digest hourly, including external Web Vitals assets. Skip upload and deployment on scheduled matches while still verifying all six routes and the briefing exclusion. Push and dispatch continue to deploy.

The staged diff passed whitespace checks. GitHub checks and post-merge execution remain separate evidence. Roll back through a reviewed PR while preserving security restrictions.

## Verify dashboard supporting assets before skipping a deployment · December 15, 2026

Check published dependencies on digest matches and after deployments. Retry transient asset errors, republish on a scheduled mismatch and preserve the private briefing exclusion. Validate upload ID and allow ten seconds for artifact indexing. Local tests detected a missing and a corrupt script even with a matching digest. The existing public dashboard assets passed comparison. The indexing delay cannot guarantee API availability. Added read-only PR checks for workflow syntax, action pins, timeouts, writes, error suppression and push filters.

The staged diff passed whitespace checks. GitHub checks and post-merge execution remain separate evidence. Roll back through a reviewed PR while preserving security restrictions.

## Wait for the exact Pages artifact before deployment · December 15, 2026

Grant Actions read access only to deployment. Poll this run for the expected nonempty, unexpired artifact instead of sleeping a fixed interval. Fail before deployment on unavailable content. Local lint and five readiness cases passed.

The staged diff passed whitespace checks. GitHub checks and post-merge execution remain separate evidence. Roll back through a reviewed PR while preserving security restrictions.

## Include visitor-facing HTML in scheduled dashboard recovery · December 15, 2026

Compare each staged index with its live directory URL before skipping publication. Keep the briefing exclusion and post-deployment checks. Tested missing, stale, corrupt, empty and matching pages, plus eleven workflow policy regressions. No production fault injection.

The staged diff passed whitespace checks. GitHub checks and post-merge execution remain separate evidence. Roll back through a reviewed PR while preserving security restrictions.

## Protect active Pages deployments from cancellation · December 18, 2026

Serialize production deployments. Only superseded pull request checks can cancel. Keep existing triggers, artifact checks and live verification.

Workflow lint, cancellation regression and dashboard asset tests passed locally. GitHub results are tracked on the associated PR.
Revert through a signed PR if necessary. No live failure injection or credential rotation was performed.
