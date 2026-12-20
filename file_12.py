SYSTEM = ("Kamu adalah Kasno, penulis skenario kartun. Tulis naskah panel-ready: "
          "setiap panel punya deskripsi visual, kamera, durasi, dan dialog. "
          "Ikuti skema: content/prompts/script_schema.json. Jawab JSON valid.")


async def run(ctx, idea: dict) -> str:
    prompt = (
        f"Tulis naskah kartun 5 menit (8-15 panel) dari ide ini: {idea}. "
        'Format JSON sesuai script_schema: {"episode_id":..., "title_working":..., '
        '"scenes":[{"scene_id":"S01","panels":[{"panel_id":"S01_P01",'
        '"duration_sec":3.0,"description":"...","camera":"medium",'
        '"dialogue":[{"speaker":"...","text":"...","emotion":"neutral"}]}]}]}'
    )
    return await ctx["llm"].complete(SYSTEM, prompt)
