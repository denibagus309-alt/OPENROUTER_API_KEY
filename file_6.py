import asyncio, os
from dotenv import load_dotenv

load_dotenv()

from cartoon_pipeline import run_episode

if __name__ == "__main__":
    topik = os.getenv("TOPIC", "persahabatan di desa pesisir")
    print(f"[run] topik={topik!r}")
    asyncio.run(run_episode(topic=topik))
