ai-studio-kartun/
├── .github/workflows/pipeline.yml
├── .gitignore
├── .env.example
├── requirements.txt
├── README.md
├── run.py
├── cartoon_pipeline.py
├── backend/
│   ├── __init__.py
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── llm_client.py
│   │   ├── image_gen.py
│   │   └── storage.py
│   └── agents/
│       ├── __init__.py
│       ├── kreatif_cartoon.py
│       ├── kasno_cartoon.py
│       ├── susanti_character.py
│       ├── santi_sinta_nur_world.py
│       └── desy_qc.py
├── content/prompts/
│   ├── style_lock.json
│   ├── character_schema.json
│   └── script_schema.json
└── docs/struktur.md
