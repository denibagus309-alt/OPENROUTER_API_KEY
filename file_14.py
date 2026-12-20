"""Santi-Sinta-Nur: Set + Props + Lighting per scene.
GAGAL-SAFE: jika LLM menghasilkan JSON tidak valid, pipeline tetap lanjut
dengan world brief minimal (fallback), supaya produksi tidak macet."""

import json

SYSTEM = ("Kamu adalah tim art department kartun (Santi=set, Sinta=props, Nur=lighting). "
          "Buat world brief per scene. Jawab JSON valid.")


FALLBACK = {
    "world_briefs": [{
        "scene_id": "S01",
        "set": "lokasi default sesuai logline",
        "props": ["prop umum 1", "prop umum 2"],
        "lighting": "daylight lembut, kontras flat cel-shading",
    }]
}


async def run(ctx, script_json: str) -> str:
    prompt = (
        f"Dari naskah ini, buat world brief per scene (set, props, lighting). "
        f"Format JSON: {{\"world_briefs\":[{{\"scene_id\":\"S01\",\"set\":\"...\","
        f"\"props\":[...],\"lighting\":\"...\"}}]}}\n\n{script_json[:6000]}"
    )
    try:
        raw = await ctx["llm"].complete(SYSTEM, prompt)
        json.loads(raw[raw.find("{"):raw.rfind("}") + 1])  # validasi
        return raw
    except (json.JSONDecodeError, ValueError):
        return json.dumps(FALLBACK, ensure_ascii=False)
