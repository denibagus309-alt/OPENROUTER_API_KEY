SYSTEM = "Kamu adalah Produser Kreatif studio kartun YouTube. Selalu jawab dalam JSON valid."


async def run(ctx, topic: str, n: int = 3) -> str:
    prompt = (
        f"Buat {n} ide episode film kartun 5 menit tentang: {topic}. "
        'Format JSON: [{"judul":..., "logline":..., "hook_3_detik":..., "moral":...}]'
    )
    return await ctx["llm"].complete(SYSTEM, prompt)
