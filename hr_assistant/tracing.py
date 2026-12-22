"""Step 0b: LangSmith tracing.

LangSmith tracing needs no wiring in our own code - LangChain looks for
LANGSMITH_TRACING / LANGSMITH_ENDPOINT / LANGSMITH_API_KEY / LANGSMITH_PROJECT
directly in the environment (loaded from .env by config.py) and, if
tracing is turned on, automatically sends a trace of every LLM call,
tool call, and agent step to your LangSmith project.

This module doesn't turn tracing on - the env vars already do that. All
it does is log, once per run, whether tracing is active, so it's obvious
from the logs (see logger.py) whether this run was traced.
"""