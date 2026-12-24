# Streamlit Community Cloud deployment

This guide covers the three Streamlit applications in this portfolio. The GitHub source files are prepared for Community Cloud, but each app becomes publicly reachable only after it is deployed from the owner's Streamlit workspace.

## Deployment coordinates

| App | GitHub repository | Branch | Entrypoint | Dependency file |
|---|---|---|---|---|
| LLM Provider Resilience Lab | `Hrithikesh-Computer/llm-api-resilience` | `main` | `dashboard/app.py` | Root `requirements.txt` |
| Research Intelligence | `Hrithikesh-Computer/research-intelligence` | `main` | `dashboard/app.py` | Root `requirements.txt` |
| Agentic AI Authority Simulator | `Hrithikesh-Computer/production-agentic-ai` | `feat/interactive-simulation-app` | `examples/constitutional-authority-simulator/app.py` | `examples/constitutional-authority-simulator/requirements.txt` |

The Authority Simulator is on a feature branch because its implementation is still under review. Deploying from that branch does not merge its pull request.

## Deploy each app

1. Open [Streamlit Community Cloud](https://share.streamlit.io/).
2. Sign in and connect the GitHub account that owns these public repositories. Community Cloud requires repository admin access to deploy.
3. Select **Create app** → **Yup, I have an app**.
4. Enter the repository, branch, and entrypoint exactly as shown in the table above.
5. Open **Advanced settings** and choose **Python 3.12**.
6. Leave the Secrets field empty for these three demonstration apps. Do not paste service-account JSON, API keys, or other credentials.
7. Optionally request a short custom URL:
   - `llm-provider-resilience-lab`
   - `research-intelligence-lab`
   - `agentic-authority-simulator`
   
   Custom subdomains are subject to availability; Streamlit may require a different name.
8. Click **Deploy** and wait for the app to finish building.
9. Open the resulting URL and exercise the smoke checks below. Record the exact URL Streamlit assigns; do not infer it from the repository name.

## Smoke checks

### LLM Provider Resilience Lab
- Load the landing page.
- Run the healthy-provider scenario.
- Run the timeout and HTTP 503 scenarios.
- Run the recovery scenario and confirm the result is labelled as a deterministic offline simulation.

### Research Intelligence
- Confirm the app loads without a preloaded collection.
- Upload a small, valid JSONL research collection.
- Check that the collection, topic, citation, gap, alert, and evidence tabs render.
- Download a report if the uploaded collection contains enough records.

The app analyzes the selected collection. It does not automatically fetch live scholarly data just by opening the dashboard.

### Agentic AI Authority Simulator
- Load the landing page.
- Run an allowed and a denied execution scenario.
- Inspect the decision trace and audit/intake views.
- Confirm that the UI identifies the data as synthetic and does not claim to connect to a live CRM or identity provider.

## Operational boundaries

- These are public demonstration apps. Do not enter private research, personal data, employer data, credentials, or confidential records.
- The LLM lab and authority simulator use synthetic/offline scenarios and do not need secrets.
- Research Intelligence supports user-uploaded JSONL. Any local saved-query or alert-history files written by the app may be ephemeral on hosted infrastructure and must not be treated as durable storage.
- A successful deployment proves that the hosted app starts. It does not establish production readiness, security certification, live provider integration, or persistent storage.
- Streamlit Community Cloud runs the app from the repository root. Keep dependency manifests at the root or beside the app entrypoint, and use forward-slash paths.

## Official Streamlit guidance

- [Deploy an app](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)
- [File organization](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/file-organization)
- [App dependencies](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies)
- [Secrets management](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management)
