
# Product Backlog: [Nombre del Producto Cloud-Native]

**Última actualización:** [Fecha]

## 1. Visión del Producto

*   **Para:** [Equipo de Desarrollo/Operaciones]
*   **Quien:** necesita desplegar y gestionar aplicaciones de forma escalable y resiliente.
*   **El:** [Nombre del Producto] es una plataforma de microservicios contenerizados.
*   **Que:** se despliega en Google Kubernetes Engine (GKE) Autopilot para abstraer la gestión de la infraestructura.
*   **A diferencia de:** los despliegues monolíticos tradicionales.
*   **Nuestro producto:** automatiza la construcción, el despliegue y la monitorización, permitiendo entregas más rápidas y fiables.

---

## 2. Roadmap de Arquitectura y Producto

*Vista de alto nivel de las epics de infraestructura y funcionalidades. Cada epic se enlaza a un issue de GitHub con la etiqueta `epic`.*

### Q1: Fundación de la Plataforma

*   [#201] **Epic: Configuración del Clúster de GKE Autopilot:** Provisionar y configurar el clúster base.
*   [#202] **Epic: Contenerización del Backend:** Empaquetar el servicio de backend en una imagen de Docker.
*   [#203] **Epic: Contenerización del Frontend:** Empaquetar la aplicación cliente en una imagen de Docker.
*   [#204] **Epic: Pipeline de CI/CD Inicial (Cloud Build):** Automatizar la construcción y el despliegue en GKE.

### Q2: Gestión y Seguridad

*   [#205] **Epic: Implementación de API Gateway:** Centralizar y asegurar el acceso a las APIs del backend.
*   [#206] **Epic: Configuración de Ingress:** Exponer el frontend de forma segura a internet.
*   [#207] **Epic: Observabilidad (Logging y Monitoring):** Integrar Cloud Logging y Monitoring para todos los servicios.

---

## 3. Backlog del Producto e Infraestructura

*Lista priorizada de User Stories (funcionalidades) y Enabler Stories (tareas de infraestructura). Todo enlazado a issues de GitHub.*

| Prioridad | ID del Issue | Story                                                                | Tipo          | Estimación (SP) | Estado  | Notas                               |
| :-------- | :----------- | :------------------------------------------------------------------- | :------------ | :---------------- | :------ | :---------------------------------- |
| **Alta**  | [#301]       | Como DevOps, quiero un Dockerfile para el servicio de backend.       | `Enabler`     | 5                 | `To Do` | Bloquea el despliegue del backend.  |
| **Alta**  | [#302]       | Como DevOps, quiero un manifiesto de Deployment para el backend.     | `Enabler`     | 3                 | `To Do` | Depende de [#301].                  |
| **Media** | [#303]       | Como usuario, quiero ver la página de inicio del frontend.           | `User Story`  | 8                 | `To Do` | Requiere que el frontend se despliegue. |
| **Media** | [#304]       | Como DevOps, quiero un manifiesto de Service para el backend.        | `Enabler`     | 2                 | `To Do` | Para comunicación interna.          |
| **Baja**  | [#305]       | Como desarrollador, quiero ver los logs de mi servicio en Cloud Logging. | `User Story`  | 5                 | `To Do` |                                     |

---

## 4. Sprint Backlog

*Contenido del sprint actual. Se enlaza al proyecto de GitHub (Sprint Board).*

*   **Sprint Actual:** [Sprint K1: Fundación del Clúster](#)
*   **Fechas:** [Fecha de inicio] - [Fecha de fin]
*   **Objetivo del Sprint (Sprint Goal):** Tener el clúster de GKE Autopilot creado y el servicio de backend desplegado manualmente.

---

## 5. Integración con DevOps y Kubernetes

### 5.1. Definición de "Hecho" (Definition of Done - DoD) para Microservicios

*   [ ] El código está en la rama `main`.
*   [ ] La imagen de Docker está construida y subida a **Artifact Registry**.
*   [ ] La pipeline de Cloud Build finaliza con éxito.
*   [ ] Los manifiestos de Kubernetes (`deployment.yaml`, `service.yaml`) están aplicados en el clúster.
*   [ ] El servicio está desplegado y saludable (`healthy`) en el entorno de **Staging** en GKE.
*   [ ] Las pruebas de aceptación del Product Owner han sido superadas.
*   [ ] La configuración de API Gateway (si aplica) está actualizada.
*   [ ] **(Opcional)** Desplegado en el entorno de **Producción** en GKE.

### 5.2. Flujo de Trabajo en GitHub (GitOps con Cloud Build)

1.  **Issue y Rama:** El trabajo comienza en una rama (`feature/...`).
2.  **Dockerfile:** Se crea o actualiza el `Dockerfile` del servicio.
3.  **Manifiestos de K8s:** Se crean o actualizan los archivos `.yaml` en la carpeta `kubernetes/`.
4.  **Pull Request (PR):** Se abre un PR contra `main`.
5.  **CI (Integración Continua) - `cloudbuild.yaml`:**
    *   Se activa con el PR.
    *   Construye la imagen de Docker.
    *   La sube a Artifact Registry con un tag único (ej: el hash del commit).
    *   **NO despliega automáticamente en el PR.**
6.  **CD (Despliegue Continuo) - `cloudbuild.yaml`:**
    *   Se activa al fusionar el PR a `main`.
    *   Aplica los manifiestos de Kubernetes al clúster de GKE, apuntando a la nueva imagen de Docker.
    *   Esto actualiza el servicio de forma declarativa (GitOps).

### 5.3. Gestión de Entornos en GKE

*   **Namespaces:** Usaremos namespaces en GKE para separar entornos.
    *   `staging`: Despliegues automáticos desde `main`.
    *   `production`: Despliegues manuales o desde una rama `release`.
*   **GKE Autopilot:** Abstrae la gestión de nodos. Nos enfocamos solo en los manifiestos de la aplicación.

---

## Cómo usar este Backlog con GitHub

*   **Issues:** Para `User Stories` y `Enabler Stories`. Usa etiquetas como `backend`, `frontend`, `infra`, `gke`, `api-gateway`.
*   **Projects:** Tableros Kanban para los Sprints.
*   **Código:**
    *   `odoo-app/backend/`: Código fuente y Dockerfile del backend.
    *   `odoo-app/frontend/`: Código fuente y Dockerfile del frontend.
    *   `odoo-app/kubernetes/`: Manifiestos `.yaml` de Kubernetes.
    *   `cloudbuild.yaml`: Define la pipeline de CI/CD.
