import httpx
from fastapi import HTTPException
from ..config import get_settings
from ..agents import Agent


async def generate_reply(agent: Agent, history: list[dict], user_message: str) -> str:
    settings = get_settings()
    if not settings.llm_api_key or not settings.llm_model:
        raise HTTPException(status_code=503, detail="AI provider is not configured. Set LLM_API_KEY and LLM_MODEL on the server.")
    messages = [{"role": "system", "content": agent.system_prompt}]
    messages.extend(history[-20:])
    messages.append({"role": "user", "content": user_message})
    url = settings.llm_base_url.rstrip("/") + "/chat/completions"
    try:
        async with httpx.AsyncClient(timeout=httpx.Timeout(45.0, connect=10.0)) as client:
            response = await client.post(
                url,
                headers={"Authorization": f"Bearer {settings.llm_api_key}"},
                json={"model": settings.llm_model, "messages": messages, "temperature": 0.4},
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
    except (httpx.HTTPError, KeyError, IndexError, TypeError, ValueError) as exc:
        raise HTTPException(status_code=502, detail="The configured AI provider did not return a usable response.") from exc
