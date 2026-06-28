"""Deploy the API container to Azure Container Instances (staging)."""

from __future__ import annotations

import logging

from azure.identity import DefaultAzureCredential
from azure.mgmt.containerinstance import ContainerInstanceManagementClient
from azure.mgmt.containerinstance.models import (
    Container,
    ContainerGroup,
    ContainerPort,
    EnvironmentVariable,
    ImageRegistryCredential,
    IpAddress,
    Port,
    ResourceRequests,
    ResourceRequirements,
)

from src.utils.config import get_deployment_config
from src.utils.env import get_env

logger = logging.getLogger(__name__)


def deploy_aci(image_tag: str) -> dict[str, str]:
    """Deploy container group to ACI and return FQDN."""
    subscription_id = get_env("AZURE_SUBSCRIPTION_ID", required=True)
    resource_group = get_env("AZURE_RESOURCE_GROUP", required=True)
    registry = get_env("AZURE_CONTAINER_REGISTRY", required=True)
    location = get_env("AZURE_LOCATION", "eastus")

    deployment = get_deployment_config()
    aci_cfg = deployment["deployment"]["aci"]
    port = int(aci_cfg["port"])
    dns_label = get_env("ACI_DNS_LABEL", aci_cfg["dns_label_prefix"])
    group_name = get_env("ACI_NAME", "aci-mlops-staging")

    full_image = image_tag if ".azurecr.io" in image_tag else f"{registry}.azurecr.io/{image_tag}"

    client = ContainerInstanceManagementClient(DefaultAzureCredential(), subscription_id)

    container = Container(
        name="mlops-api",
        image=full_image,
        resources=ResourceRequirements(
            requests=ResourceRequests(cpu=float(aci_cfg["cpu"]), memory_in_gb=float(aci_cfg["memory_gb"]))
        ),
        ports=[ContainerPort(port=port)],
        environment_variables=[
            EnvironmentVariable(name="MODEL_VERSION", value=get_env("MODEL_VERSION", "1")),
            EnvironmentVariable(name="DEPLOY_ENV", value="staging"),
        ],
    )

    group = ContainerGroup(
        location=location,
        containers=[container],
        os_type="Linux",
        ip_address=IpAddress(ports=[Port(protocol="TCP", port=port)], type="Public", dns_name_label=dns_label),
        image_registry_credentials=[
            ImageRegistryCredential(server=f"{registry}.azurecr.io", username=registry, password=get_env("ACR_PASSWORD", required=True))
        ],
    )

    result = client.container_groups.begin_create_or_update(resource_group, group_name, group).result()
    fqdn = result.ip_address.fqdn
    url = f"http://{fqdn}:{port}"
    logger.info("ACI deployed: %s", url)
    return {"fqdn": fqdn or "", "url": url, "resource_group": resource_group, "name": group_name}


def main() -> None:
    """CLI entry point."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    image = get_env("DEPLOY_IMAGE_TAG", required=True)
    info = deploy_aci(image)
    print(info)


if __name__ == "__main__":
    main()
