import datetime as dt
from dotenv import load_dotenv
import anthropic
from prompts import SYSTEM_PROMPT, USER_PROMPT

load_dotenv()
MODEL = "claude-sonnet-5-5"

SEARCH_TOOL = {
    "type": "web_search_20250305",
    "name": "web_search",
    "max_uses": 15,                        # cost cap: at most 15 searches per run
    "user_location": {"type": "approximate", "country": "IN", "timezone": "Asia/Kolkata"},
}


def run_agent() -> str:
    client = anthropic.Anthropic()
    today = dt.date.today().isoformat()
    messages = [{"role": "user", "content": USER_PROMPT.format(today=today)}]

    # The agent loop: keep going until Claude says it's finished.
    for _ in range(5):
        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
            system=SYSTEM_PROMPT,
            messages=messages,
            tools=[SEARCH_TOOL],
        )

        # Show what the agent searched for, so you can watch it think.
        for block in response.content:
            if block.type == "server_tool_use":
                print("Searching:", block.input.get("query"))

        if response.stop_reason == "pause_turn":
            # A long search session was paused. Send it back so Claude continues.
            messages.append({"role": "assistant", "content": response.content})
            continue
        break

    # The digest is the text blocks of the final response.
    return "".join(b.text for b in response.content if b.type == "text")


if __name__ == "__main__":
    print(run_agent())