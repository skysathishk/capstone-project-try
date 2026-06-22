import uuid

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

from src.config.observability import CostTracker, configure_langsmith

APP_NAME = "ecombot1"

# Configure LangSmith on startup
configure_langsmith()


async def make_runner(agent):
    session_service = InMemorySessionService()
    runner = Runner(agent=agent, app_name=APP_NAME, session_service=session_service)

    user_id = f"user-{uuid.uuid4().hex[:6]}"
    session_id = f"session-{uuid.uuid4().hex[:8]}"

    await session_service.create_session(
        app_name=APP_NAME,
        user_id=user_id,
        session_id=session_id,
    )
    
    # Initialize cost tracking for this session
    cost_tracker = CostTracker(session_id)
    
    return runner, user_id, session_id, cost_tracker
