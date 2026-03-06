# ╔══════════════════════════════════════════════╗
# ║  CODE RUSHERS — .gitignore                   ║
# ╚══════════════════════════════════════════════╝

# ── ENVIRONMENT ──────────────────────────────────
.env
*.env.local
*.env.production

# ── PYTHON ───────────────────────────────────────
__pycache__/
*.py[cod]
*.pyo
*.pyd
.Python
env/
venv/
.venv/
*.egg-info/
dist/
build/
.pytest_cache/
.coverage
htmlcov/

# ── DATABASE ─────────────────────────────────────
*.db
*.sqlite
*.sqlite3

# ── OS FILES ─────────────────────────────────────
.DS_Store
Thumbs.db
desktop.ini

# ── EDITOR ───────────────────────────────────────
.vscode/
.idea/
*.swp
*.swo

# ── LOGS ─────────────────────────────────────────
*.log
logs/
