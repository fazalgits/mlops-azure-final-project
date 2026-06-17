# Cost Plan — Azure Resources

**Rule:** Do not create a paid resource until the team (and trainer, for expensive items) has reviewed this table.

## Cost awareness levels

| Level | Meaning |
|-------|---------|
| Free / negligible | Storage pennies, metadata, local dev |
| Low | < ~$5/day if left running |
| Medium | ~$5–20/day if left running |
| High | > ~$20/day if left running |

Prices vary by region and Azure pricing changes — treat numbers as **planning estimates**, not quotes.

---

## Resources by phase

| Resource | Phase | Purpose | Cost level | Smallest practical config | Stop / delete |
|----------|-------|---------|------------|---------------------------|---------------|
| Resource Group | 5+ | Container for all assets | Free (container) | One RG per team | Delete RG at cleanup |
| Storage Account | 5 | Blob + DVC remote | Low | Standard_LRS, hot tier | Delete with RG |
| Azure ML Workspace | 7 | Training + registry | Low (workspace) + compute | Basic workspace | Delete with RG |
| AML Compute Cluster | 7 | Training jobs | **Medium–High when running** | `Standard_DS3_v2`, min 0 nodes, max 1 | Set min nodes = 0; delete cluster after training |
| Azure Container Registry | 14 | Store Docker images | Low (Basic SKU) | Basic | Delete with RG |
| Azure Container Instances | 15 | Staging API | Medium while running | 1 vCPU, 1 GB RAM | Delete container after tests |
| Azure Kubernetes Service | 18 | Production API | **High** | 1 node, small VM SKU (e.g. B2s) | Delete cluster after demo |
| Log Analytics Workspace | 19 | Monitor / App Insights backend | Low–Medium | Pay per GB ingested | Delete with RG |
| Application Insights | 19 | API telemetry | Low–Medium | Connected to Log Analytics | Delete with RG |
| Public IP (with ACI/AKS) | 15, 18 | Reach API | Low | Unavoidable for public demo | Released when resource deleted |
| Key Vault (optional) | 13+ | Secrets | Low | Standard tier | Delete with RG |

---

## Resources we will NOT create in Phase 1

- AKS
- AML compute cluster
- ACI
- ACR
- Any billable compute

---

## Cost control practices

1. **Train locally first** (Phase 6) before Azure ML compute (Phase 7).
2. **Scale AML cluster to zero** when idle (`min_nodes: 0`).
3. **Delete ACI** staging containers when not actively testing.
4. **Create AKS only in Phase 18** after trainer architecture sign-off.
5. **Delete entire resource group** in Phase 26 using `scripts/cleanup_resources.py`.
6. **Set Azure budget alert** in portal (recommended one-time manual step).

---

## Approval checklist (copy before each spend)

```text
Resource name:
Estimated daily cost:
Purpose:
Who approved:
Delete plan:
Date to delete:
```

---

## OpenRouter API

Not Azure — billed per token on OpenRouter.

- Generate report **only after quality gate pass**
- Use concise prompts
- Store reports locally; do not re-call LLM on every drift check

---

## GitHub Actions

Public repos: Actions minutes may be free with limits.

Private repos: may consume billable minutes — check your GitHub plan.

---

## Cleanup (Phase 26)

The cleanup script will target (config-driven):

- ACI container groups
- AKS cluster
- AML compute cluster
- Optional: entire resource group delete

**Always verify** in Azure Portal → Cost Management after cleanup.
