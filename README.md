# covea - dépôt sandbox pour le template Release « Agentic Software Delivery »

Petite app Python (sans dépendance) servant de cible aux agents IA :
- `app/main.py` : serveur HTTP (`/` et bientôt `/health`)
- `tests/` : tests unitaires (unittest)
- `.github/workflows/` : CI, CodeQL, déploiements **simulés** (staging, production par paliers), smoke/perf, rollback
- `POLICY.md` : politiques évaluées par l'agent de contrôle des politiques
