"""hello_agent.py — minimal clinic-intake agent. v1: loop + code-enforced guards.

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
    "You are a clinic appointment-intake assistant. Admin only: never diagnose, "
    "never give medical advice, never judge urgency. Check the calendar first, "
    "then create an appointment request. Be brief."
)

# ---------- Synthetic data + tool implementations (boilerplate) ----------
SLOTS = {
    "2026-12-21": ["09:00", "10:30", "14:00"],
    "2026-12-22": [],  # fully booked
}

TOOLS = [
    {
        "name": "check_calendar",
        "description": "List free appointment slots for a date (YYYY-MM-DD).",
        "input_schema": {
            "type": "object",
            "properties": {"date": {"type": "string"}},
            "required": ["date"],
        },
    },
    {
        "name": "create_appointment_request",
        "description": (
            "Create an appointment request for the human receptionist queue. "
            "Admin only: no diagnosis, no medical advice."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "patient_name": {"type": "string"},
                "date": {"type": "string"},
                "time": {"type": "string"},
                "reason_category": {"type": "string"},
            },
            "required": ["patient_name", "date", "time", "reason_category"],
        },
    },
]


def check_calendar(date: str) -> dict:
    return {"date": date, "free_slots": SLOTS.get(date, [])}


def create_appointment_request(
    patient_name: str, date: str, time: str, reason_category: str
) -> dict:
    if time not in SLOTS.get(date, []):
        return {"error": "slot not available"}
    return {"request_id": f"REQ-{date[-2:]}{time[:2]}", "status": "queued_for_receptionist"}


TOOL_FUNCS = {
    "check_calendar": check_calendar,
    "create_appointment_request": create_appointment_request,
}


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
        print(run_agent("Hi, I am Maria Keller. I need a check-up on 2026-12-21 at 10:30.", cap))
    except GuardTripped as e:
        print(f"HARD STOP: {e}")
