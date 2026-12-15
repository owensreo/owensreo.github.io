
## Publish validated static dashboards without private briefings · December 15, 2026

Remove retired host requests, direct unsigned commits and public briefing output. Preserve manual and scheduled refreshes plus the Web Vitals source. Verify six routes and require HTTP 404 for the retired JSON. Static assets do not establish live data freshness.

Workflow syntax and staged diff checks passed. GitHub checks and post-merge execution remain separate evidence. Roll back through a reviewed PR while preserving security restrictions.

## Run static Pages publication on GitHub-hosted Ubuntu · December 15, 2026

After repeated checkout proxy failures, move only the dashboard job to GitHub-hosted Ubuntu. Keep the existing source key, Pages environment and public route checks. Verify removal after deployment.

Workflow syntax and staged diff checks passed. GitHub checks and post-merge execution remain separate evidence. Roll back through a reviewed PR while preserving security restrictions.

## Skip unchanged hourly dashboard publications · December 15, 2026

Check the assembled site digest hourly, including external Web Vitals assets. Skip upload and deployment on scheduled matches while still verifying all six routes and the briefing exclusion. Push and dispatch continue to deploy.

The staged diff passed whitespace checks. GitHub checks and post-merge execution remain separate evidence. Roll back through a reviewed PR while preserving security restrictions.
