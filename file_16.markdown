# AI Studio Kartun

Pipeline multi-agent untuk produksi film kartun YouTube.

## Menjalankan lokal
1. `pip install -r requirements.txt`
2. `copy .env.example .env` lalu isi OPENROUTER_API_KEY
3. `python run.py`

## Menjalankan via GitHub Actions
1. Settings → Secrets → tambah `OPENROUTER_API_KEY`
2. Tab Actions → Cartoon Pipeline → Run workflow → isi topik
3. Unduh hasil di Artifacts
