"""Four synthetic FastAPI port reviews with Deployment Fixer 1.0.0. No builds."""
import asyncio
import json
from pathlib import Path
import sys
import tempfile

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

TOOL = "plan_deployment_readonly"
APP = '''from fastapi import FastAPI
app = FastAPI()
@app.get("/health")
def health():
    return {"status": "ok"}
'''
CASES = (
    # label, EXPOSE, Uvicorn --port, extra arguments, expected reviewer decision
    ("aligned", 8000, 8000, [], "test runtime"),
    ("mismatch", 8000, 9000, [], "hold: ports differ"),
    ("implicit", None, 8000, [], "check: no EXPOSE"),
    ("reload", 8000, 8000, ["--reload"], "hold: blocked"),
)


def fixture(folder, exposed, port, extra):
    folder.mkdir()
    cmd = ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", str(port), *extra]
    lines = ["FROM python:3.12-slim", "WORKDIR /app", "COPY requirements.txt .",
             "RUN pip install -r requirements.txt", "COPY app.py .", "USER 10001"]
    if exposed is not None:
        lines.append(f"EXPOSE {exposed}")
    lines.append("CMD " + json.dumps(cmd))
    for path, text in {"app.py": APP, "Dockerfile": "\n".join(lines) + "\n",
                       "requirements.txt": "fastapi\nuvicorn\n"}.items():
        (folder / path).write_text(text, encoding="utf-8")


def review(report, exposed):
    # This comparison is specific to the single-stage fixtures above.
    meta = report["metadata"]
    if meta.get("assessment_complete") is not True:
        return "hold: incomplete"
    if report["verdict"] != "plan_ready":
        return "hold: " + report["verdict"]
    app = meta["deployment_plan"]["application"]
    if app["health_path"] != "/health" or app["health_runtime_verified"] is not False:
        return "check: unexpected health evidence"
    if exposed is None:
        return "check: no EXPOSE"
    cmd = app["start_command"]
    if app["container_port"] != exposed or cmd.count("--port") != 1:
        return "check: unexpected port evidence"
    if cmd[cmd.index("--port") + 1] != str(exposed):
        return "hold: ports differ"
    return "test runtime"


async def run(root):
    executable = "deployfixer-mcp.exe" if sys.platform == "win32" else "deployfixer-mcp"
    server = StdioServerParameters(command=str(Path(sys.executable).with_name(executable)))
    async with stdio_client(server) as (reader, writer):
        async with ClientSession(reader, writer) as client:
            await client.initialize()
            if [t.name for t in (await client.list_tools()).tools] != [TOOL]:
                raise RuntimeError("Check the installed local server")
            for label, exposed, port, extra, expected in CASES:
                folder = root / label
                fixture(folder, exposed, port, extra)
                reply = await client.call_tool(TOOL, {"path": str(folder)})
                if reply.is_error:
                    raise RuntimeError(f"{label}: tool error")
                report = reply.structured_content or json.loads(reply.content[0].text)
                decision = review(report, exposed)
                if decision != expected:
                    raise RuntimeError(f"{label}: inspect changed evidence ({decision})")
                app = report["metadata"]["deployment_plan"]["application"]
                cmd = app["start_command"]
                actual = cmd[cmd.index("--port") + 1]
                if actual != str(port) or report["coverage"]["execution"] != "not_performed":
                    raise RuntimeError("Unexpected command or execution evidence")
                print(label, report["verdict"], app["container_port"], actual, decision, sep=" | ")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="fastapi-ports-") as scratch:
        asyncio.run(asyncio.wait_for(run(Path(scratch).resolve()), timeout=45))
