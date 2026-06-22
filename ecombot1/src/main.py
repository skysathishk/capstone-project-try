import asyncio
import os
import textwrap

from google.genai import types

from src.agents.support_agent import support_agent
from src.config.routing import route_model_for_prompt
from src.session import make_runner


def _build_message(text: str) -> types.Content:
    return types.Content(role="user", parts=[types.Part(text=text)])


def _wrap(text: str) -> str:
    return textwrap.fill(text, width=74, initial_indent="    ", subsequent_indent="    ")


async def _ask(runner, user_id: str, session_id: str, prompt: str) -> str:
    reply = ""
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session_id,
        new_message=_build_message(prompt),
    ):
        if event.content and event.content.parts:
            for part in event.content.parts:
                if getattr(part, "text", None):
                    reply += part.text
    return reply.strip()


async def main() -> None:
    if not os.environ.get("OPENROUTER_API_KEY"):
        print("\n[ERROR] OPENROUTER_API_KEY is not set. Add it to .env\n")
        return

    print("+===============================================================+")
    print("| eComBot v10 — Production-Ready Multi-Agent System            |")
    print("+===============================================================+\n")

    runner, user_id, session_id, cost_tracker = await make_runner(support_agent)

    while True:
        try:
            prompt = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if prompt.lower() in {"q", "quit", "exit"}:
            break
        if not prompt:
            continue

        route = route_model_for_prompt(prompt)
        print(
            f"\n[router] route={route['route']} model={route['selected_model']} "
            f"fallback={route['fallback_model']}"
        )

        reply = await _ask(runner, user_id, session_id, prompt)
        print(f"\n[eComBot]\n{_wrap(reply or '[no text returned]')}\n")

    # Print session summary
    summary = cost_tracker.get_summary()
    print("\n+===============================================================+")
    print("| Session Summary                                              |")
    print("+===============================================================+")
    print(f"Session ID:      {summary['session_id']}")
    print(f"Duration:        {summary['duration_seconds']:.2f}s")
    print(f"Total Calls:     {summary['num_calls']}")
    print(f"Input Tokens:    {summary['total_input_tokens']}")
    print(f"Output Tokens:   {summary['total_output_tokens']}")
    print(f"Total Cost:      ${summary['total_cost_usd']:.4f}")
    print("+===============================================================+")
    print("Goodbye.")


if __name__ == "__main__":
    asyncio.run(main())
