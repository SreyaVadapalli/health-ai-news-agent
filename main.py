import os
import datetime as dt
from pathlib import Path
import requests
from dotenv import load_dotenv
from agent import run_agent

load_dotenv()


def save_markdown(digest: str) -> Path:
    today = dt.date.today().isoformat()
    folder = Path("digests")
    folder.mkdir(exist_ok=True)
    path = folder / f"{today}.md"
    path.write_text(f"# Healthcare AI Digest - {today}\n\n{digest}\n", encoding="utf-8")
    return path


def post_to_slack(digest: str) -> None:
    webhook = os.environ.get("SLACK_WEBHOOK_URL")
    if not webhook:
        return                      # Slack is optional: skip quietly
    r = requests.post(webhook, json={"text": digest[:39000]}, timeout=30)
    r.raise_for_status()            # stops with an error if Slack refused it


if __name__ == "__main__":
    digest = run_agent()
    if not digest.strip():
        raise SystemExit("The agent returned no text. Check the logs above.")
    print("Saved", save_markdown(digest))
    post_to_slack(digest)