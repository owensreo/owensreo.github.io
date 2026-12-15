# Verify dashboard supporting assets before skipping a deployment

## Objective
Check published dependencies on digest matches and after deployments. Retry transient asset errors, republish on a scheduled mismatch and preserve the private briefing exclusion. Validate upload ID and allow ten seconds for artifact indexing.

## Existing behavior
The repository lacks a persistent PR check for changes to workflow permissions, trigger filters, error handling and action pins.

## Proposed behavior
Run checksum-verified actionlint and compare workflow YAML with the reviewed exceptions in .github/ci/workflow-policy.json.

## Constraints
Keep signed commits, protected branches and production destinations. Do not run live deployment commands from pull requests.

## Security considerations
Use a read-only validation job. Review any change to the policy file together with the corresponding YAML.

## Implementation milestones
Inspect existing triggers, apply the scoped changes, validate locally and verify the signed PR head before merge.

## Validation
Local tests detected a missing and a corrupt script even with a matching digest. The existing public dashboard assets passed comparison. The indexing delay cannot guarantee API availability.

## Rollback considerations
Use a reviewed revert of affected code and policy together. Preserve the restrictions on production writes.

## Decisions made during implementation
Keep checks in this repository to avoid introducing cross-repository credentials or a deployment dependency.

## Final outcome
Implemented for PR review. GitHub execution and any live verification are separate from local results.
