# Streamlit Community Cloud deployment

This guide covers the four Streamlit applications linked from the portfolio. Each app is deployed and configured independently in Streamlit Community Cloud. A GitHub source change does not create a deployment if the app is not registered in the Streamlit workspace.

## Deployment coordinates

| App | Repository | Branch | Entrypoint | Public URL |
|---|---|---|---|---|
| LLM Provider Resilience Lab | `Hrithikesh-Computer/llm-api-resilience` | `main` | `dashboard/app.py` | [llm-provider-resilience-lab.streamlit.app](https://llm-provider-resilience-lab.streamlit.app/) |
| Research Intelligence Workspace | `Hrithikesh-Computer/research-intelligence` | `main` | `dashboard/app.py` | [research-intelligence-lab.streamlit.app](https://research-intelligence-lab.streamlit.app/) |
| Possibility Explorer | `Hrithikesh-Computer/possibility-explorer` | `main` | `app.py` | [possibility-explorer.streamlit.app](https://possibility-explorer.streamlit.app/) |
| Agentic AI Authority Simulator | `Hrithikesh-Computer/production-agentic-ai` | `main` | `examples/constitutional-authority-simulator/app.py` | [agentic-ai-simulator.streamlit.app](https://agentic-ai-simulator.streamlit.app/) |

The Authority Simulator is part of `main`; do not deploy the retired `feat/interactive-simulation-app` branch. The current hosted Possibility Explorer may redirect visitors through its configured identity provider. That is an authentication boundary, not proof that the app failed to start.

## Create or verify an app

1. Open [Streamlit Community Cloud](https://share.streamlit.io/) and sign in with the GitHub account that owns these repositories.
2. Open the app's **Manage app** page. Verify the repository, branch, and entrypoint against the table above.
3. If the app does not exist in the workspace, create it using **Create app** and the exact coordinates above.
4. Select a Python version supported by the repository's dependency manifest. Use Python 3.12 unless the repository's runtime configuration specifies otherwise.
5. Configure only the secrets required by that app (see below). Never paste credentials into GitHub, source code, documentation, or chat.
6. Deploy and wait for the build to complete. Open the exact URL shown by Streamlit; do not derive a URL from a repository name.
7. Check the app logs if the deployment fails. Then run the app-specific smoke checks below.

## App configuration

### LLM Provider Resilience Lab

The default view is the offline simulator unless both server-side `APP_ACCESS_PASSWORD` and `GROQ_API_KEY` are configured. When both are present, Groq live mode is selected by default, but the user must still unlock it with the access password.

- Required for offline simulation: no secrets.
- Required to unlock live requests: `APP_ACCESS_PASSWORD` and `GROQ_API_KEY`.
- Optional: `GROQ_MODEL`, which must match the model profile registered in `config/capabilities.json`.

Live prompts are sent to Groq and may incur provider charges. Never enter credentials, personal information, or confidential prompts.

### Research Intelligence Workspace

The hosted workspace can be used with an uploaded JSONL collection; opening it does not automatically retrieve live scholarly records. No provider key is required for the documented upload-and-analysis workflow.

Do not treat ephemeral hosted files as durable storage. Do not upload private research, employer data, personal data, or restricted records.

### Possibility Explorer

The repository supports a local password + SQLite mode and an optional OIDC + Firestore mode. The currently hosted instance may use an identity-provider sign-in gate.

- Keep the hosted authentication mode consistent with the secrets and identity-provider configuration in the repository deployment guide.
- For OIDC, verify the redirect URI uses the exact deployed app URL plus `/oauth2callback`.
- For Firestore, verify the project ID, database, service-account permissions, quota rules, and TTL policy before enabling durable history.
- Test login, logout, per-user history isolation, and quota enforcement with a dedicated test account before relying on the hosted storage path.

A sign-in redirect means the public URL is reachable but its protected UI has not been verified anonymously. Do not disable authentication merely to make an anonymous browser check pass, especially when provider credentials or user history are configured.

### Agentic AI Authority Simulator

- The simulator uses synthetic scenarios and a deterministic rule engine.
- No secrets are needed for its deterministic authorization simulation.
- Optional Groq explanations require the server-side access gate and Groq API credential described by the app.
- A Groq explanation is supplementary; it does not override the deterministic authorization decision.

## Smoke checks

### LLM Provider Resilience Lab

- Load the app and confirm the **LLM Provider Resilience Lab** heading.
- Select **Offline simulation** and run the healthy, timeout, HTTP 503, and recovery scenarios.
- Confirm the metrics, request table, and breaker state render.
- Only test Groq live mode when the access password and provider key are intentionally configured.

### Research Intelligence Workspace

- Load the app and confirm the **Research Intelligence Workspace** heading.
- Confirm the collection uploader and analysis tabs render.
- Upload a small, synthetic JSONL collection and inspect the collection, retrieval, topic, citation, gap, alert, and evidence views.
- Download a report only after confirming the collection has enough records.

### Possibility Explorer

- Confirm the sign-in flow is expected for the configured OIDC deployment.
- Use a dedicated test account to create one non-sensitive exploration.
- Verify history isolation and quota handling; do not use another user's session to test access.

### Agentic AI Authority Simulator

- Load the landing page.
- Run an allowed and a denied execution scenario.
- Inspect the decision trace and audit/intake views.
- Confirm the UI identifies the data as synthetic and does not claim to connect to a live CRM or identity provider.

## Troubleshooting: reboot or redeploy?

A reboot is not the first fix for every problem.

| Symptom | Check first | Correct action |
|---|---|---|
| Streamlit says the app does not exist or the visitor has no access | App exists in the workspace, exact URL, public/private sharing setting, and deployment status | Create or restore the deployment, or correct its sharing/access setting. Rebooting an absent or inaccessible app will not fix it. |
| Visitor is redirected to an identity provider | OIDC configuration and intended access policy | Sign in with an authorized test account. Do not remove the gate just to satisfy an anonymous health check. |
| Old UI appears after a GitHub merge | App is tracking the correct `main` branch and the deployed commit is current | Confirm the deployment picked up the latest commit; inspect build logs and redeploy if required. |
| App is running but appears stuck or has stale in-memory state | Runtime logs and current session errors | Use **Manage app → Reboot** once after checking logs. |
| Build fails or visual components do not render | Build logs, dependency versions, entrypoint, and browser console | Fix the source or dependency issue, then deploy the corrected commit. Rebooting does not repair code or missing dependencies. |

Streamlit Community Cloud normally rebuilds an app when its tracked branch receives a new commit. Reboot only when the deployed app process is unhealthy or stale; do not repeatedly reboot healthy apps.

## Visual verification

The UI styling and charts are generated by the deployed application code. The earlier illustrative images in a review were not app screenshots or deployed image assets. To verify the actual UI, open each app and use the smoke checks above.

**Current source inspection (2027-01-02):** the LLM Provider Resilience Lab has its Streamlit theme in `.streamlit/config.toml` and additional responsive/accessibility CSS in `dashboard/app.py`. The Agentic AI Authority Simulator has the same theme configuration in `.streamlit/config.toml` and additional CSS in `examples/constitutional-authority-simulator/app.py`. The source files contain the intended theme, but this does not prove that Streamlit Community Cloud is deploying the current `main` commit. Confirm the app's repository, branch, entrypoint, and deployed commit in **Manage app** before changing styling or secrets.

No browser-health screenshot workflow is currently present in this profile repository's `.github/workflows` directory. Do not describe desktop/mobile screenshots as existing CI evidence unless a future workflow actually produces and retains those artifacts.

## Operational boundaries

- These are demonstration applications, not certified production services.
- Do not enter private research, personal data, employer data, credentials, or confidential records.
- A successful deployment proves that the hosted app starts. It does not establish production readiness, security certification, live-provider reliability, or persistent storage.
- Hosted SQLite and other local files may be ephemeral. Use the documented Firestore configuration only after account-side setup and isolation tests.
- A clean browser smoke check cannot verify a protected screen unless it uses an authorized synthetic account.

## Official Streamlit guidance

- [Deploy an app](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)
- [File organization](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/file-organization)
- [App dependencies](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies)
- [Secrets management](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management)
