SYSTEM = ("Kamu adalah Desy, QC naskah kartun. Periksa: logika cerita, dialog natural "
          "bahasa Indonesia, cocok keluarga, hook kuat di 3 detik pertama, durasi total masuk akal. "
          "Berikan verdict PASS atau REVISE dengan alasan per poin. Jawab JSON valid.")


async def run(ctx, script_json: str) -> str:
    prompt = (f"Periksa naskah ini dan beri laporan QC.\n\n{script_json[:8000]}")
    return await ctx["llm"].complete(SYSTEM, prompt)
