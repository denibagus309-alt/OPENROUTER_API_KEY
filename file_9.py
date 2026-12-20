"""Stub image generation — implementasi nyata menyusul (Replicate/Fal).
Saat ini hanya membuat brief visual per panel ke output/image_briefs.json."""
import json


def briefs_from_script(script: dict) -> list[dict]:
    briefs = []
    for scene in script.get("scenes", []):
        for panel in scene.get("panels", []):
            briefs.append({
                "panel_id": panel["panel_id"],
                "prompt": panel.get("description", ""),
                "camera": panel.get("camera", "medium"),
            })
    return briefs


def save_briefs(script: dict, path: str = "output/image_briefs.json") -> str:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(briefs_from_script(script), f, ensure_ascii=False, indent=2)
    return path
