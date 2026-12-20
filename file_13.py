import json

SYSTEM = ("Kamu adalah Susanti, desainer karakter kartun. Buat character sheet "
          "lengkap mengikuti content/prompts/character_schema.json. "
          "Field 'seed' adalah kunci konsistensi — tetapkan sekali, jangan diubah. "
          "Jawab JSON valid.")


async def run(ctx, idea: dict) -> str:
    prompt = (
        f"Dari ide ini: {idea}, buat character sheet untuk 1 protagonist dan 1 pendamping. "
        'Format JSON: [{"character_id":"slug","display_name":"...","seed":12345,'
        '"face":{"shape":"...","eyes":{...}},"hair":{...},"wardrobe":{...},'
        '"expression_set":["neutral","happy","sad"]}]'
    )
    raw = await ctx["llm"].complete(SYSTEM, prompt)
    return raw
