import json
import re
import time
import urllib.request
import subprocess

REPO = "SupriyaSingho/wisecow"
IMAGE = "ghcr.io/supriyasingho/wisecow"
WORKFLOW = "Wisecow Docker CI"

def check_github():
    url = f"https://api.github.com/repos/{REPO}/actions/runs?branch=main&event=push&per_page=10"
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "Wisecow-CD-Monitor"
        }
    )

    with urllib.request.urlopen(request, timeout=15) as response:
        data = json.loads(response.read())

    for run in data["workflow_runs"]:
        if (
            run["name"] == WORKFLOW
            and run["status"] == "completed"
            and run["conclusion"] == "success"
            and run["event"] == "push"
            and run["head_branch"] == "main"
        ):
            return run["head_sha"]

    return None

def deploy(sha):
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Invalid commit ID")

    image = f"{IMAGE}:{sha}"

    result = subprocess.run(
        ["kubectl", "get", "deployment", "wisecow", "-o", "json"],
        capture_output=True, text=True, check=True
    )

    deployment = json.loads(result.stdout)
    current = next(
        c["image"] for c in deployment["spec"]["template"]["spec"]["containers"]
        if c["name"] == "wisecow"
    )

    if current == image:
        print("Already running the latest successful image.")
        return

    print(f"Deploying image: {image}")

    subprocess.run(
        ["kubectl", "set", "image", f"deployment/wisecow",
         f"wisecow={image}"],
        check=True
    )

    subprocess.run(
        ["kubectl", "rollout", "status", "deployment/wisecow",
         "--timeout=120s"],
        check=True
    )

    print("Deployment successful!")

print("Wisecow CD monitor started. Press Ctrl+C to stop.")

while True:
    try:
        sha = check_github()
        if sha:
            deploy(sha)
        else:
            print("No successful build found yet.")

    except Exception as error:
        print(f"Check failed: {error}")

    time.sleep(60)
