# Deployment Fixer integration

[Sameagol Studios](https://sameagolstudios.com/deployment-fixer) · [Setup guide](https://sameagolstudios.com/deployment-fixer/docs) · [Sample run](https://sameagolstudios.com/deployment-fixer/demo) · [Synthetic sample ZIP](https://mcp.sameagolstudios.com/deployment-fixer/demo/demo.zip)

The Studio sample uses synthetic data and needs no account. Studio signup is private. The hosted instructions below apply to existing organizations. Keep credentials on the service that issued them.

<!-- contentsweep-proven-capability:begin -->
> Review a FastAPI container for ECS Express before anyone touches AWS.

A static assessment with file-linked blockers and a checklist of the remaining image, IAM and runtime prerequisites.

Read-only bounded static FastAPI assessment. No imports, builds, cloud credentials, AWS execution, automatic fixes, runtime readiness assurance or infrastructure cost quote. Five trials per verified organization; $20/10 hosted plans. Free local tools. Supported completed assessments count even when blocked; unsupported/incomplete/platform failures do not.

The demo shows reload and root-user blockers with file evidence, a supported assessment, and an unsupported stateful input without a hosted debit.

[Setup guide](https://sameagolstudios.com/deployment-fixer/docs) · [Workflow example](demo/README.md) · [Recorded output](demo/expected.json)
<!-- contentsweep-proven-capability:end -->


[Product guide](https://sameagolstudios.com/deployment-fixer/docs) · [Existing workspace](https://mcp.contentsweep.ai/deployment-fixer/app)

Assess bounded stateless FastAPI source/configuration and get evidence, gaps and an advisory ECS Express plan. Five trial plans per verified organization; $20/10 thereafter. A supported completed assessment consumes one plan even with blocking findings. Unsupported/incomplete/platform failures are free. Product wallets and caps are separate; no subscription or automatic replenishment.

## Free local tools

Python 3.12+ is required. Download the [wheel](https://mcp.contentsweep.ai/deployment-fixer/download), compare it to the [SHA256 manifest](https://mcp.contentsweep.ai/deployment-fixer/downloads/manifest.json), then install in a separate environment:

```sh
python3.12 -m venv .venv-deployment-fixer
.venv-deployment-fixer/bin/python -m pip install './contentsweep_deployment_fixer-1.0.0-py3-none-any.whl[mcp]'
.venv-deployment-fixer/bin/deployfixer examples/supported/source --format json
```

Example paths refer to the prepared distribution bundle. Local MCP command: `.venv-deployment-fixer/bin/deployfixer-mcp`; sole tool: `plan_deployment_readonly`. Local analysis is free and requires no organization key. In this local-only wheel, a complete assessment exits 0 even when its JSON verdict is `blocked`; incomplete analysis exits 5. Inspect the verdict and coverage. This wheel contains no hosted billing or AWS execution adapter.

## Why does a FastAPI health check fail when the deployment plan says ready?

Start with the container port and the server command. Imagine a health check that targets port 8000. This Dockerfile documents 8000, but its command asks Uvicorn to listen on 9000.

```dockerfile
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "9000"]
```

[Docker's EXPOSE instruction](https://docs.docker.com/reference/dockerfile/#expose) documents the intended port. It does not publish a port or set the application's listener. [Uvicorn's port setting](https://uvicorn.dev/settings/) controls the listener in this command. If the service is meant to use 8000, review changing the final argument to `"8000"`. Confirm the actual service target and any runtime overrides first.

### Try four local checks

For a recorded assessment, see the [Sameagol Studios sample](https://sameagolstudios.com/deployment-fixer/demo). For the four live local checks below, use the wheel installation above. From the root of this examples repository, run the [Python example](demo/compare_ports.py). It uses the local `plan_deployment_readonly` MCP tool on four synthetic folders that it creates and removes. It makes no cloud requests, builds no image and starts no application. Tested with Python 3.12, Deployment Fixer 1.0.0 and MCP 2.3.0.

```sh
.venv-deployment-fixer/bin/python demo/compare_ports.py
```

The columns show the case, planner verdict, plan port, Uvicorn port and the example's review decision.

```text
aligned | plan_ready | 8000 | 8000 | test runtime
mismatch | plan_ready | 8000 | 9000 | hold: ports differ
implicit | plan_ready | 8000 | 8000 | check: no EXPOSE
reload | blocked | 8000 | 8000 | hold: blocked
```

The example supplies the last column. The planner reports `plan_ready` for the first three cases. The third omits `EXPOSE`, so 8000 in the plan is a default. The fourth uses `--reload` and remains blocked even though the ports match. These comparisons assume one Dockerfile and one explicit Uvicorn command.

### What to hand off

Check `metadata.assessment_complete` before using the verdict. If analysis is incomplete, stop and inspect the reported issues. For a complete report, compare `container_port` and `start_command` under `metadata.deployment_plan.application` with the Dockerfile and service configuration. Keep other findings in the review, including the mutable base image in this example.

The recorded route is `/health`. The planner reports `health_runtime_verified: false`. Before release, test the built image at the intended port and path with the intended runtime settings. Record the image identity, target and observed response. See the [FastAPI predeployment checklist for ECS Express Mode](https://builder.aws.com/content/3NvOuUAjfb4mE9SJy5N3ZmQ0RU2/a-fastapi-predeployment-checklist-for-ecs-express-mode).

## Can I use this FastAPI deployment plan for a stateful service?

Check the scope of the assessment before acting on the suggested settings. The [Deployment Fixer sample ZIP](https://sameagolstudios.com/deployment-fixer/demo) contains two small applications with a health route. One also imports a database client.

Run this Python 3 comparison next to the extracted `fixtures` directory. It reads static reports. It never builds a container or contacts AWS.

```python
import json
from pathlib import Path
for case in ("stateful-unsupported", "supported"):
    report = json.loads(Path("fixtures", case, "report.json").read_text())
    app = report["assessment"]["metadata"]["deployment_plan"]["application"]
    print(case, app["stateful"], report["verdict"], report["configuration_gaps"])
```

The first line shows `True unsupported ['image_uri']`. Open the corresponding `source/app.py` and look for `import psycopg`. That signal takes this sample outside the supported scope. It cannot tell you where a real application stores its data.

The supported control shows `False plan_ready ['image_uri']`. Both lack an image identifier. Supplying one would still leave the first application’s state question open. Document the state dependency and its recovery requirements for review. Keep the database code intact. A plan alone gives no evidence that an image was built or a service deployed.

## Hosted API/MCP

Verified-email signup, product activation and an organization key are required. Connect Streamable HTTP MCP to `https://mcp.contentsweep.ai/v1/deployment-fixer/mcp/` with `X-API-Key` or a bearer organization key. Never put credentials in a URL.

Use upload → preview → quote → explicit authorized start → bounded polling → report and receipt. Save and reuse the original quote/idempotency key after an uncertain response. Funding is a separate customer action. Read/download calls add no debit. See `skills/review-fastapi-deployment/references/hosted-workflow.md` for exact tools and HTTP equivalents.

Uploads accept 1–200 relative Python, Dockerfile and text configuration files, 1 MiB/file, 10 MiB source and 12 MiB encoded. Exclude private environment/credential files. Source expires in 24h, reports in 7d, operational receipts in 30d; financial identities remain separately. No imports, builds, image pulls, cloud credentials, resource changes, automatic fixes, runtime readiness verification or infrastructure cost quote.

## FastAPI release preflight

Run your Dockerfile lint, then hand the deployment reviewer the static assessment. From the public example repository, run the following after installing the reviewed local wheel:

```sh
.venv-deployment-fixer/bin/deployfixer demo/fixtures/blocked/source --format json > ecs-express-review.json
```

Check the report verdict even when the command exits 0. The blocked example points to reload and root execution in the Dockerfile. For an approved candidate, run the same command with `demo/fixtures/supported/source` and give the deployer the report with the image, task roles, service port and health path to verify. The AWS reviewer can then run the account-side prerequisite check. [Hadolint CLI](https://github.com/hadolint/hadolint#cli) · [AWS ECS Express prerequisites](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-getting-started.html)

## Examples and distribution

The checked-in `examples/` contain owned synthetic inputs and qualified reference reports. Install the maintained skill using the public-source instructions below. The engine and MCP connection are separate setup steps. `server.json` describes the hosted MCP interface; catalog acceptance and client qualification are tracked separately. Internal qualification does not establish customer adoption.

<!-- contentsweep-skill-distribution:begin -->
## Install the agent skill

Install this skill in the intended project, then choose the coding agents you use:

```sh
npx skills add SameagolStudios/deployment-fixer --skill review-fastapi-deployment
```

For Claude Code, add the Sameagol Studios marketplace and install this product:

```sh
claude plugin marketplace add SameagolStudios/supplier-feed-examples
claude plugin install contentsweep-deployment-fixer@contentsweep
```

The marketplace contains Supplier Feeds, Data Quality Gate, Inspector, Schema Mapper, DAG Doctor and Deployment Fixer. Each plugin loads its existing product skill and companion references. Installation grants no upload, spending, business-rule approval or destination-write permission. MCP connections and runtime dependencies are configured separately using the bundled [agent setup](skills/review-fastapi-deployment/references/hosted-workflow.md). Review the supported scope, privacy, free/local options and current hosted pricing before use.
<!-- contentsweep-skill-distribution:end -->

<!-- contentsweep-client-distribution:begin -->
## Gemini, Kilo, Cline and Cursor

Proven static FastAPI deployment assessments with file-linked blockers and support checks. Repeatable hosted and free local demos; no builds or AWS actions.

Follow [client installation and recovery](CLIENTS.md). Native configuration examples, required settings, the existing skill and supported scope are included. Catalog submission and acceptance are recorded separately.
<!-- contentsweep-client-distribution:end -->

<!-- contentsweep-product-demo:begin -->
## Reproduce the product demo

Find FastAPI deployment blockers before granting AWS access.

[Sample walkthrough](https://sameagolstudios.com/deployment-fixer/demo) · [Runnable package](demo/README.md) · [Native agent evidence](demo/agent-evidence.json)

Owned synthetic input, actual recorded output, expected stop cases, checksums, installation and pricing. The page reports native agent verification separately from deterministic MCP checks. Live hosted execution uses your own private credentials and explicit evaluation allowance.
<!-- contentsweep-product-demo:end -->

## If a FastAPI plan finds a health route, is the image ready to deploy?

The [Deployment Fixer demo](https://sameagolstudios.com/deployment-fixer/demo) includes two stateless FastAPI fixtures with the same `/health` route. One plan is blocked because the supplied Dockerfile picks root and uses Uvicorn reload. Compare the saved evidence with Python 3 from the extracted demo.

```python
import json
from pathlib import Path

for case in ("blocked", "supported"):
    saved = json.loads(Path("fixtures", case, "report.json").read_text())
    assessment = saved["assessment"]
    app = assessment["metadata"]["deployment_plan"]["application"]
    print(case, app["health_path"], app["health_runtime_verified"],
          saved["verdict"], saved["configuration_gaps"])
    print([finding["id"] for finding in assessment["findings"]])
```

Both rows show `/health`, `False` for runtime verification and a missing image URI. The blocked report adds root and reload findings to the mutable-image finding shared by both. Review the Dockerfile first. After an authorized build, capture the exact image identifier and check startup and the health route against that image before considering a deploy. A local plan keeps that follow-up outside the assessment.

[Try both fixtures and inspect their plan reports](https://sameagolstudios.com/deployment-fixer/demo).

## Which port should a FastAPI deployment plan use when the start command changes?

A health route identifies a path. The process start command identifies the port where the server is expected to listen. The [Deployment Fixer sample](https://sameagolstudios.com/deployment-fixer/demo) shows how to trace that setting before handing off an image.

Run Python 3 beside the extracted fixtures to compare the supplied command and the saved plan.

```python
import json
from pathlib import Path

case = Path("fixtures", "supported")
report = json.loads((case / "report.json").read_text())
app = report["assessment"]["metadata"]["deployment_plan"]["application"]
cmd = app["start_command"]
print(cmd[cmd.index("--port") + 1], app["container_port"], app["health_path"])
```

Expect `8000 8000 /health`. In a local variant, changing just the command to use port 9000 leaves the proposed container port at 8000 because the Dockerfile still declares `EXPOSE 8000`. Aligning the declaration changes the proposed port to 9000 and leaves the route at `/health`. Review both settings and make sure the health check targets the actual listening port. After an authorized build, test the actual command and route inside that exact image.

[Download the sample service and plan](https://sameagolstudios.com/deployment-fixer/demo).
