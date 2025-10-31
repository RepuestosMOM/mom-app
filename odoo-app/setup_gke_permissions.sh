#!/bin/bash

# --- Configuración ---
# Valores actualizados con el clúster que acabamos de crear.
GKE_CLUSTER_NAME="billing-monitor-cluster"
GKE_CLUSTER_LOCATION="us-central1"
K8S_NAMESPACE="default"
K8S_SERVICE_ACCOUNT="billing-monitor-ksa"

# --- Variables (No necesitas cambiar esto) ---
export PROJECT_ID="odoo-424304"
GCP_SERVICE_ACCOUNT="billing-monitor-sa"
GCP_SA_EMAIL="${GCP_SERVICE_ACCOUNT}@${PROJECT_ID}.iam.gserviceaccount.com"
KUBECTL_PATH="/home/user/gemini-cli-mcp-odoo/.venv/bin/kubectl"

# --- 1. Configurar el proyecto en gcloud ---
echo "Configurando gcloud para usar el proyecto: ${PROJECT_ID}"
gcloud config set project ${PROJECT_ID}

# --- 2. Crear la Cuenta de Servicio de Google Cloud (IAM) ---
# Este comando dará un error si la cuenta ya existe, lo cual es esperado y seguro.
echo "Creando la cuenta de servicio de GCP: ${GCP_SERVICE_ACCOUNT}"
gcloud iam service-accounts create ${GCP_SERVICE_ACCOUNT} \
  --display-name="Billing Monitor Service Account" || echo "La cuenta de servicio de GCP ya existe, continuando."

# --- 3. Asignar los roles necesarios a la Cuenta de Servicio ---
echo "Asignando roles a ${GCP_SA_EMAIL}..."
# Rol para leer métricas
gcloud projects add-iam-policy-binding ${PROJECT_ID} \
  --member="serviceAccount:${GCP_SA_EMAIL}" \
  --role="roles/monitoring.viewer" \
  --condition=None
# Rol para invocar Cloud Functions
gcloud projects add-iam-policy-binding ${PROJECT_ID} \
  --member="serviceAccount:${GCP_SA_EMAIL}" \
  --role="roles/cloudfunctions.invoker" \
  --condition=None

# --- 4. Habilitar Workload Identity en el clúster de GKE ---
echo "Habilitando Workload Identity en el clúster ${GKE_CLUSTER_NAME}..."
gcloud container clusters update ${GKE_CLUSTER_NAME} \
    --location=${GKE_CLUSTER_LOCATION} \
    --workload-pool=${PROJECT_ID}.svc.id.goog

# --- 5. Crear la Cuenta de Servicio de Kubernetes (si no existe) ---
echo "Creando la cuenta de servicio de Kubernetes: ${K8S_SERVICE_ACCOUNT}"
${KUBECTL_PATH} apply -f - <<EOF
apiVersion: v1
kind: ServiceAccount
metadata:
  name: ${K8S_SERVICE_ACCOUNT}
  namespace: ${K8S_NAMESPACE}
EOF

# --- 6. Vincular la Cuenta de Servicio de GCP con la de Kubernetes ---
echo "Vinculando la cuenta de servicio de GCP con la de Kubernetes..."
gcloud iam service-accounts add-iam-policy-binding ${GCP_SA_EMAIL} \
  --role="roles/iam.workloadIdentityUser" \
  --member="serviceAccount:${PROJECT_ID}.svc.id.goog[${K8S_NAMESPACE}/${K8S_SERVICE_ACCOUNT}]"

echo "¡Configuración de permisos completada!"
echo "La cuenta de servicio de Kubernetes '${K8S_SERVICE_ACCOUNT}' ahora puede actuar como la cuenta de servicio de GCP '${GCP_SA_EMAIL}'."