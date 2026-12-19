"""hello_agent.py — minimal FNOL agent. v1: loop + code-enforced guards.

Synthetic data only. API key comes from .env (git-ignored).
Run:  python hello_agent.py            (normal)
      python hello_agent.py --force-cap (forces the iteration cap to trip)
"""
import json
import sys
import time

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv("../../.env")  # repo-root .env
client = Anthropic()

MODEL = "claude-sonnet-5-5"
MAX_ITERATIONS = 5   # hard cap on loop turns
MAX_SECONDS = 30     # wall-clock timeout for the whole run

SYSTEM = (
    "You are a motor-claim intake assistant. Look up the policy first, "
    "then create a first notice of loss (FNOL). Be brief."
)

# ---------- Synthetic data + tool implementations (boilerplate) ----------
POLICIES = {
    "POL-1001": {"holder": "Maria Keller", "cover": "comprehensive", "active": True},
    "POL-1002": {"holder": "Tom Brandt", "cover": "third-party", "active": False},
}

TOOLS = [
    {
        "name": "get_policy",
        "description": "Look up a motor policy by its ID.",
        "input_schema": {
            "type": "object",
            "properties": {"policy_id": {"type": "string"}},
            "required": ["policy_id"],
        },
    },
    {
        "name": "create_fnol",
        "description": "Create a first notice of loss for an active policy.",
        "input_schema": {
            "type": "object",
            "properties": {
                "policy_id": {"type": "string"},
                "incident_summary": {"type": "string"},
            },
            "required": ["policy_id", "incident_summary"],
        },
    },
]


def get_policy(policy_id: str) -> dict:
    return POLICIES.get(policy_id, {"error": f"policy {policy_id} not found"})


def create_fnol(policy_id: str, incident_summary: str) -> dict:
    policy = POLICIES.get(policy_id)
    if not policy or not policy["active"]:
        return {"error": "policy missing or inactive"}
    return {"claim_id": f"FNOL-{policy_id[-4:]}", "status": "opened"}


TOOL_FUNCS = {"get_policy": get_policy, "create_fnol": create_fnol}


class GuardTripped(Exception):
    """Raised when the iteration cap or the timeout is hit."""


# ---------- Core logic: yours ----------
def run_agent(user_message: str, max_iterations: int = MAX_ITERATIONS) -> str:
    messages = [{"role": "user", "content": user_message}]
    start = time.monotonic()

    for i in range(max_iterations):
        if time.monotonic() - start > MAX_SECONDS:
            raise GuardTripped

        response = client.messages.create(model=MODEL, max_tokens=1024, system=SYSTEM, tools=TOOLS,
                               messages=messages)
        messages += [
            {"role": "assistant", "content": response.content},
        ]

        for block in response.content:
            if block.type == "tool_use":
                print(block.id, block.name, block.input)

                func = TOOL_FUNCS["get_policy"]
                result = func(*{"policy_id": "POL-1001"})

                tool_result = {
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": json.dumps(result)
                }

                messages += {"role": "user", "content": tool_result},

  
    #   TODO(me): call client.messages.create(model=MODEL, max_tokens=1024,
    #             system=SYSTEM, tools=TOOLS, messages=messages)

    #   TODO(me): append the assistant turn to messages (role "assistant",
    #             content=response.content).

    #   TODO(me): if response.stop_reason == "end_turn": return the final text.

    #   TODO(me): if stop_reason == "tool_use": for each tool_use block, call
    #             TOOL_FUNCS[block.name](**block.input), build a tool_result
    #             block (tool_use_id=block.id, content=json.dumps(result)),
    #             then append ONE user message holding all tool_results.

    # TODO(me): after the loop ends without end_turn, raise GuardTripped
    #           ("iteration cap reached").
    raise NotImplementedError


if __name__ == "__main__":
    force = "--force-cap" in sys.argv
    # With a cap of 1, the 2-tool task cannot finish, so the cap must trip.
    cap = 1 if force else MAX_ITERATIONS
    try:
        print(run_agent("Car hit a deer on A7. My policy is POL-1001. Open a claim.", cap))
    except GuardTripped as e:
        print(f"HARD STOP: {e}")
