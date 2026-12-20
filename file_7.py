import json, os
from backend.agents import kreatif_cartoon, kasno_cartoon, desy_qc
from backend.tools.llm_client import LLMClient


def _extract_json(text: str):
    start = min([i for i in (text.find("["), text.find("{")) if i >= 0])
    end = max(text.rfind("]"), text.rfind("}"))
    return json.loads(text[start:end + 1])


async def run_episode(topic: str) -> None:
    os.makedirs("output", exist_ok=True)
    ctx = {"llm": LLMClient()}
    print("=== 1. KREATIF: membuat ide ===")
    ideas = _extract_json(await kreatif_cartoon.run(ctx, topic))
    if isinstance(ideas, dict):
        ideas = ideas.get("ideas", [ideas])
    for i, x in enumerate(ideas):
        print(f"  {i+1}. {x.get('judul', x)}")

    # Tanpa input() — pilih otomatis ide pertama (runner Actions punya no keyboard)
    idea = ideas[0]
    print(f"[auto] memilih ide: {idea.get('judul', idea)}")

    print("\n=== 2. KASNO: menulis naskah ===")
    script = await kasno_cartoon.run(ctx, idea)
    with open("output/script.json", "w", encoding="utf-8") as f:
        f.write(script)
    print("  -> output/script.json")

    print("\n=== 3. DESY: QC naskah ===")
    report = await desy_qc.run(ctx, script)
    with open("output/qc_report.json", "w", encoding="utf-8") as f:
        f.write(report)
    print(report)
