# Spec: Kubernetes Task API

## Objective

Build a small task-management HTTP API as a progressive Kubernetes learning project. The first implementation will be a FastAPI application with in-memory storage. The project will then evolve through eight explicit versions, each introducing one operational capability without hiding the Kubernetes behavior behind unnecessary abstractions.

The application is intended for local practice with Docker, Minikube, and kubectl before any cloud deployment.

## Project Evolution Path

This roadmap builds on the existing application, Compose setup, Kubernetes exercises, and AWS design work. It does not replace them with the full reference platform from *Agentic DevOps with Claude Code*. Each stage should have a useful outcome and evidence before the project adds another operational layer. The book's Claude Code-specific commands are learning references; apply their underlying specification, permission, evidence, and review principles using the available Codex workflow.

### Stage 1 — Reproducible application checks

- Add GitHub Actions CI for pull requests and pushes to the maintained branch.
- Install the declared development dependencies in a clean Python 3.12 environment and run the existing test suite.
- Build backend and frontend container images to catch packaging failures; do not publish them in this stage.
- Keep the workflow read-only with minimum repository permissions and no AWS credentials.
- Record the run result as evidence for each proposed code change.

**Exit evidence:** the workflow runs on GitHub, installs dependencies from repository files, executes tests, and builds both images successfully. Resolve any environment or dependency gaps without weakening existing tests.

### Stage 2 — Rehearse the current local delivery paths

- Preserve the Docker Compose multi-tier experience and its current frontend, API, Kafka, and consumer roles.
- Preserve Minikube and Kubernetes learning manifests, clearly distinguishing practice variants from the active deployment path.
- Validate rendered or parsed manifests and document which paths are local-only.
- Do not add a second CI workflow until one clear workflow contract requires it.

**Exit evidence:** documented local commands work from a clean checkout, manifests are unambiguous about their target, and the user can distinguish Compose behavior from Kubernetes behavior.

### Stage 3 — Basic Kubernetes deployment

- Reuse the existing backend and frontend containers and the smallest suitable Kubernetes manifests.
- Rehearse the deployment on Minikube or an already available, explicitly selected cluster before provisioning new infrastructure.
- Verify rollout status, readiness, frontend access, and API behavior through the deployed route.
- Make the in-memory storage limitation explicit: three replicas do not share task state.
- Do not introduce Argo CD, Backstage, or AI workloads as prerequisites for this stage.

**Exit evidence:** the deployment can be repeated from documented repository state and its user-facing route and health checks pass. Cluster identity is confirmed before any mutation.

### Stage 4 — AWS deployment using existing design work

- Reassess the existing [EKS/RDS design](../superpowers/specs/2026-11-15-eks-rds-deployment-design.md) and Terraform configuration before implementation; reuse and update them rather than replacing them.
- Reuse ECR image publishing and the existing EKS cluster only after inspecting account, region, cluster, node capacity, and current resources.
- Decide whether PostgreSQL/RDS is needed for the intended multi-replica behavior; distinguish application persistence from infrastructure learning.
- Resolve the design's open decisions for database size, network access, service exposure, schema initialization, backup, and cleanup before creating resources.
- Keep secrets out of Git, use least-privilege AWS identity, estimate costs, and document teardown before provisioning.
- Require explicit authorization before any AWS resource creation, modification, deployment, or other remote change.

**Exit evidence:** a reviewed resource plan, cost and exposure assessment, clean CI, deployable image references, and a tested verification/cleanup procedure. A Terraform or Kubernetes plan is review evidence, not permission to apply it.

### Stage 5 — GitOps and operational observability (optional, justified by need)

- Consider Argo CD when the project needs continuous reconciliation of version-controlled Kubernetes state; keep any bootstrap exception narrow and documented.
- Add metrics, logs, or traces to answer named operational questions, starting with the smallest useful signal path.
- Reuse existing cluster capabilities where possible instead of duplicating controllers or backends.
- Verify controller status and a real application outcome; a healthy controller alone is insufficient.

**Exit evidence:** Git is the declared source of deployment state, recovery procedures are clear, and each added signal is queryable with an owner and retention/access expectations.

### Stage 6 — AI, RAG, and MCP exploration (future, use-case gated)

- First specify one bounded, read-only use case and its users, data classification, owner, evaluation cases, and stop conditions.
- Treat an agent as a separate runtime service with its own identity, limited tools, model route, policy, budget, and telemetry. Codex used to develop the repository is not that runtime agent.
- Consider MCP as a contract for exposing purpose-built tools. Begin with read-only operations, validated inputs, bounded outputs, timeouts, and audit evidence.
- Consider RAG only when the use case needs answers grounded in an identified, permission-aware document source. Define ingestion, freshness, access control, retrieval evaluation, and deletion before indexing data. MCP may expose retrieval as a tool but does not itself implement RAG.
- Add an AI-aware gateway, guardrails, or a self-service portal only when they enforce a defined boundary or serve multiple consumers. A prompt or metadata annotation alone is not enforcement.
- Do not store prompts, credentials, or unrestricted tool results in logs by default. Correlate actor, agent, capability, outcome, request, revision, and trace with appropriate redaction and retention.

**Exit evidence:** a tested evaluation set, paired allowed/denied cases, attributable traces, explicit data and cost boundaries, and a human-controlled disable/recovery path. No agent write access is in scope without a separately reviewed design.

### Stage 7 — Production hardening and broader adoption (future)

- Promote only narrow policies after audit evidence, positive and negative fixtures, monitoring, ownership, and rollback are established.
- Add identity integration, durable secrets and data, supply-chain provenance, backup/restore, network isolation, capacity and cost controls, and external user-path checks as the chosen environment requires.
- Treat multi-cluster rollout, Backstage self-service, GPU serving, and distributed model serving as separate decisions with owners and operational evidence.

**Exit evidence:** each production control has an owner, a measurable acceptance test, and a recovery procedure; capability expansion follows successful pilot evidence rather than component count.

### Existing assets to preserve and reuse

- Docker Compose and the multi-tier design: [`docs/superpowers/specs/2026-11-15-multi-tier-compose-design.md`](../superpowers/specs/2026-11-15-multi-tier-compose-design.md).
- EKS/RDS design and its unresolved implementation decisions: [`docs/superpowers/specs/2026-11-15-eks-rds-deployment-design.md`](../superpowers/specs/2026-11-15-eks-rds-deployment-design.md) and its [implementation plan](../superpowers/plans/2026-11-15-eks-rds-deployment.md).
- Existing Terraform, ECR-oriented Kubernetes images, Kafka producer/consumer, HPA, Ingress, and Minikube variants remain learning assets. Before a stage adopts any of them, verify current repository paths, dependency assumptions, AWS resources, and whether the artifact is active, optional, or an exercise.
- Concepts from the book retained for future application: bounded phase specifications; read-only preflight; Git as desired state where GitOps is adopted; rendered-manifest validation; least privilege; explicit trust boundaries; paired denial/admission tests; structured attribution; bounded polling; and defect-to-test/runbook learning.

## Evolution Boundaries

- Implement stages in order unless evidence justifies a documented change.
- A stage may reuse and refine earlier artifacts; do not delete learning variants merely because another path becomes active.
- Do not imply that the current API implements AI, RAG, MCP, GitOps, or a developer portal unless those capabilities are actually added and verified.
- Before activating a future stage, update this specification and any linked design so scope, decisions, verification, and operational cost remain current.

## Scope and Version Roadmap

### Version 1 — FastAPI + in-memory storage

- Implement `GET /health`.
- Implement `GET /tasks`.
- Implement `POST /tasks`.
- Implement `DELETE /tasks/{task_id}`.
- Store tasks in process memory.
- Provide interactive API documentation at `/docs`.
- Run locally with Uvicorn.
- Package the app with Docker and provide a local Kubernetes Deployment and Service to practice three replicas and Pod replacement. The in-memory task list is separate in each Pod.

### Version 2 — Configuration and secrets

- Read non-sensitive settings from environment variables.
- Add a Kubernetes ConfigMap manifest for application configuration.
- Add a Kubernetes Secret manifest containing only development placeholder values.
- Keep real credentials out of Git.

### Version 3 — Container and Kubernetes Deployment

- Refine the initial Docker and Kubernetes setup with versioned image tags and reproducible deployment commands.
- Keep the ClusterIP Service accessible locally through `kubectl port-forward`.

### Version 4 — Replicas and health checks

- Extend the initial three-replica exercise with dedicated readiness and liveness semantics.
- Add tests or demonstrations of probe failures and rolling replacement.
- Compare desired, current, and ready replica counts during a rollout.

### Version 5 — Horizontal scaling

- Define CPU requests and limits.
- Enable Metrics Server in Minikube.
- Add a HorizontalPodAutoscaler.
- Observe scaling behavior under generated load.

### Version 6 — Persistence

- Replace in-memory task storage with a persistence layer.
- Add a Kubernetes PersistentVolumeClaim for local practice.
- Document the limitation that a local PVC is not a production backup strategy.

### Version 7 — Jobs and scheduled backups

- Add a repeatable backup command or script.
- Add a Kubernetes Job manifest for an on-demand backup.
- Add a CronJob manifest for scheduled backups.
- Make backup execution observable through logs and Job status.

### Version 8 — Cloud-ready deployment

- Keep the application image portable.
- Separate environment-specific Kubernetes configuration from application code.
- Document deployment considerations for one selected cloud provider.
- Do not provision or modify cloud resources as part of this initial implementation.

## Tech Stack

- Python 3.12 or the locally available compatible Python 3 version.
- FastAPI.
- Uvicorn.
- Pytest for tests.
- Docker for image packaging from Version 3 onward.
- Kubernetes manifests in YAML.
- Minikube for local Kubernetes practice.

Dependencies should remain minimal. Do not add a database, ORM, migration tool, or cloud SDK before the version that requires it.

## Version 1 Commands

Create an isolated environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
```

Run the development server:

```powershell
python -m uvicorn app.main:app --reload
```

Run tests:

```powershell
python -m pytest -q
```

## Project Structure

```text
app/
  __init__.py
  main.py
tests/
  test_api.py
requirements.txt
requirements-dev.txt
README.md
Dockerfile
.dockerignore
AGENTS.md
k8s/
  deployment.yaml
  service.yaml
docs/
  specs/
    2026-11-14-kubernetes-task-api.md
```

Version 1 also contains `Dockerfile`, `.dockerignore`, `k8s/deployment.yaml`, and `k8s/service.yaml` for the requested local replica exercise. Future versions may add persistence modules and backup tooling.

## API Contract for Version 1

### `GET /health`

Returns HTTP 200 and a small JSON object indicating that the process is running.

### `GET /tasks`

Returns HTTP 200 and a JSON array of tasks currently held in memory.

### `POST /tasks`

Accepts a JSON body with a required non-empty title and returns the created task with a generated integer ID.

Invalid input returns HTTP 422 using FastAPI validation behavior.

### `DELETE /tasks/{task_id}`

Deletes an existing task and returns HTTP 204. If the ID does not exist, returns HTTP 404.

## Code Style

- Use type annotations for request models, response models, and functions.
- Use Pydantic models for API input and output.
- Keep in-memory state in a small, explicit module.
- Use clear `snake_case` names.
- Avoid global framework magic beyond the FastAPI application instance and the intentionally in-memory store.

Example style:

```python
class TaskCreate(BaseModel):
    title: str = Field(min_length=1)


@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate) -> Task:
    task = Task(id=next_id(), title=payload.title, completed=False)
    tasks[task.id] = task
    return task
```

## Testing Strategy

Version 1 must include API tests for:

- Health endpoint success.
- Empty task list.
- Task creation.
- Validation of an empty title.
- Deletion of an existing task.
- 404 for a missing task.

Tests must use an in-process test client and must not require Docker, Minikube, a cloud provider, or network access.

## Boundaries

- Always: keep Version 1 local and minimal; validate request data; run tests before declaring completion; keep real secrets out of the repository; use repository-relative paths in project files.
- Ask first: adding a production database; changing the public API contract; adding authentication; adding cloud resources; adding CI/CD or external services; changing the version roadmap.
- Never: commit credentials; use cloud resources without explicit authorization; remove tests to make a failure pass; add Kubernetes manifests before the corresponding application behavior exists; claim Kubernetes verification without running it.

## Success Criteria for Version 1

- The API starts with the documented Uvicorn command.
- `/docs` is available locally.
- All four endpoints behave according to the API contract.
- The six required API behaviors are covered by passing tests.
- The application has no database or cloud dependency.
- The README explains how to install, run, test, and exercise the API.

## Open Questions

- None required to implement Version 1. The persistence technology for Version 6 remains intentionally undecided until the in-memory and Kubernetes workflow has been completed.
