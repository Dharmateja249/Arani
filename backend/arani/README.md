# Backend ownership

The current application composes only the operational foundation. Reserve these
module boundaries for the corresponding implementation slices in the
[published domain design](../../docs/domain-database-and-security-design.md).

| Ownership | Schemas and behavior |
| --- | --- |
| Workspace and identity | Workspace, actor, session and assignment |
| Brief and academic catalog | Briefs, versions, prerequisites, concepts and sources |
| Selection and contribution | Selections, scope, drafts, immutable artifacts and receipts |
| Review | Criteria, independent review bases and authorized decisions |
| Private evidence and operations | Derived evidence, scoped audit and operational endpoints |

The foundation has no business tables. Use the
[local setup instructions](../../config/README.md) for operation.
