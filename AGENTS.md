# Agent instructions

GitOps repository for deploying managed Kubernetes tools (Harbor, etc.).

Follow org defaults: https://github.com/DataKnifeAI/.github/blob/main/AGENTS.md
Shared skills: https://github.com/DataKnifeAI/agent-skills

Do not add vendor-only instruction files (`CLAUDE.md`, `.cursorrules`, Copilot
copies, Cursor `.mdc`).

## This repository

### GitOps Tools

GitOps configs for managed Kubernetes tools (e.g. Harbor) on `nprd-apps` / `managed-tools`.

## Key paths

- `<tool>/base/` — generic manifests
- `<tool>/overlays/<cluster>/` — cluster-specific overlays

## Conventions

- Kustomize base + overlays; declarative GitOps only
- Always set requests/limits and useful labels (`app`, `managed-by`)
- Never commit secrets; use external secret management
