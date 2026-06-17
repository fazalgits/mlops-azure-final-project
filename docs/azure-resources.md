# Azure Resources Inventory

**Status:** Planned — nothing provisioned yet.

Full provisioning begins in **Phase 5** (Storage) and later phases. See [COST_PLAN.md](../../COST_PLAN.md) before creating each resource.

## Planned resources

| Resource | Azure name (placeholder) | Created in phase |
|----------|--------------------------|------------------|
| Resource Group | `rg-mlops-student-team` | 5 |
| Storage Account | `stmlopsstudent001` | 5 |
| Blob container | `mlops-data` | 5 |
| Azure ML Workspace | `amlw-mlops-student` | 7 |
| AML Compute Cluster | `cpu-cluster-mlops` | 7 |
| Container Registry | `acrmlopsstudent001` | 14 |
| Container Instance | `aci-mlops-staging` | 15 |
| Kubernetes Service | `aks-mlops-prod` | 18 |
| Log Analytics | `law-mlops` | 19 |
| Application Insights | `appi-mlops-api` | 19 |
| Service Principal | `sp-mlops-github` | 3 (GitHub) / Azure AD |

Replace placeholder names with your team naming convention before provisioning.

## Naming rules

- Storage account: lowercase, no hyphens, globally unique
- ACR: lowercase alphanumeric only, globally unique
- Document final names here when created

## Cleanup

All resources deleted in **Phase 26** via `scripts/cleanup_resources.py`.
