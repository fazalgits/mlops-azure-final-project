"""Deploy the API to Azure Kubernetes Service (production)."""

from __future__ import annotations

import logging
import time

from kubernetes import client, config

from src.utils.config import get_deployment_config
from src.utils.env import get_env

logger = logging.getLogger(__name__)


def load_k8s_config() -> None:
    """Load kubeconfig from default location or AKS env."""
    kubeconfig = get_env("KUBECONFIG")
    if kubeconfig:
        config.load_kube_config(config_file=kubeconfig)
    else:
        try:
            config.load_kube_config()
        except Exception:
            config.load_incluster_config()


def deploy_aks(image_tag: str) -> dict[str, str]:
    """Create/update Kubernetes deployment and service."""
    deployment_cfg = get_deployment_config()["deployment"]["aks"]
    namespace = get_env("AKS_NAMESPACE", deployment_cfg["namespace"])
    deployment_name = deployment_cfg["deployment_name"]
    service_name = deployment_cfg["service_name"]
    replicas = int(deployment_cfg["replicas"])
    port = int(get_deployment_config()["deployment"]["aci"]["port"])

    registry = get_env("AZURE_CONTAINER_REGISTRY", required=True)
    full_image = image_tag if ".azurecr.io" in image_tag else f"{registry}.azurecr.io/{image_tag}"

    load_k8s_config()
    apps = client.AppsV1Api()
    core = client.CoreV1Api()

    _ensure_namespace(core, namespace)

    container = client.V1Container(
        name="mlops-api",
        image=full_image,
        ports=[client.V1ContainerPort(container_port=port)],
        env=[
            client.V1EnvVar(name="MODEL_VERSION", value=get_env("MODEL_VERSION", "1")),
            client.V1EnvVar(name="DEPLOY_ENV", value="production"),
            client.V1EnvVar(
                name="APPLICATIONINSIGHTS_CONNECTION_STRING",
                value=get_env("APPLICATIONINSIGHTS_CONNECTION_STRING", ""),
            ),
        ],
    )

    template = client.V1PodTemplateSpec(
        metadata=client.V1ObjectMeta(labels={"app": deployment_name}),
        spec=client.V1PodSpec(containers=[container]),
    )

    deployment = client.V1Deployment(
        metadata=client.V1ObjectMeta(name=deployment_name),
        spec=client.V1DeploymentSpec(
            replicas=replicas,
            selector=client.V1LabelSelector(match_labels={"app": deployment_name}),
            template=template,
        ),
    )

    try:
        apps.patch_namespaced_deployment(deployment_name, namespace, deployment)
        logger.info("Updated deployment %s", deployment_name)
    except client.exceptions.ApiException:
        apps.create_namespaced_deployment(namespace, deployment)
        logger.info("Created deployment %s", deployment_name)

    service = client.V1Service(
        metadata=client.V1ObjectMeta(name=service_name),
        spec=client.V1ServiceSpec(
            selector={"app": deployment_name},
            ports=[client.V1ServicePort(port=port, target_port=port)],
            type="LoadBalancer",
        ),
    )

    try:
        core.patch_namespaced_service(service_name, namespace, service)
    except client.exceptions.ApiException:
        core.create_namespaced_service(namespace, service)

    external_ip = _wait_for_external_ip(core, namespace, service_name)
    url = f"http://{external_ip}:{port}" if external_ip else "pending"
    return {"deployment": deployment_name, "service": service_name, "url": url, "image": full_image}


def _ensure_namespace(core: client.CoreV1Api, namespace: str) -> None:
    try:
        core.read_namespace(namespace)
    except client.exceptions.ApiException:
        core.create_namespace(client.V1Namespace(metadata=client.V1ObjectMeta(name=namespace)))


def _wait_for_external_ip(core: client.CoreV1Api, namespace: str, service_name: str, timeout: int = 120) -> str:
    deadline = time.time() + timeout
    while time.time() < deadline:
        svc = core.read_namespaced_service(service_name, namespace)
        if svc.status.load_balancer and svc.status.load_balancer.ingress:
            return svc.status.load_balancer.ingress[0].ip or ""
        time.sleep(5)
    return ""


def main() -> None:
    """CLI entry point."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    image = get_env("DEPLOY_IMAGE_TAG", required=True)
    info = deploy_aks(image)
    print(info)


if __name__ == "__main__":
    main()
