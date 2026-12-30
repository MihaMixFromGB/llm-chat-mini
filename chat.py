import asyncio
import os
import time

from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

# OpenAI SDK сам берёт ключ из OPENAI_API_KEY — кладём туда значение из LLM_API_KEY,
# чтобы ключ не появлялся в коде.
os.environ["OPENAI_API_KEY"] = os.environ["LLM_API_KEY"]


async def main() -> None:
    base_url = os.environ["LLM_BASE_URL"]
    model = os.environ["LLM_MODEL"]

    async with AsyncOpenAI(base_url=base_url, timeout=60.0) as client:
        started = time.perf_counter()
        response = await client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "привет"}],
        )
        elapsed = time.perf_counter() - started

    print(response.choices[0].message.content)
    usage = response.usage
    if usage is not None:
        print(f"tokens: prompt={usage.prompt_tokens} completion={usage.completion_tokens}")
    print(f"time: {elapsed:.2f}s")


if __name__ == "__main__":
    asyncio.run(main())