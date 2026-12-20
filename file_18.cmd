git init
git add .
git status                  ← pastikan .env TIDAK muncul
git commit -m "init: cartoon pipeline + GH Actions"
git branch -M main
git remote add origin https://github.com/USERNAME/ai-studio-kartun.git
git push -u origin main
