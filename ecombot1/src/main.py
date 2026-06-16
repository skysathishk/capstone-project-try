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

    print("\n+===============================================================+")
    print("| eComBot v5 — Integrated Support Agent                       |")
    print("+===============================================================+\n")

    runner, user_id, session_id = await make_runner(support_agent)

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

    print("Goodbye.")


if __name__ == "__main__":
    asyncio.run(main())
