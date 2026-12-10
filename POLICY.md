# Politique de livraison

| Id | Règle |
|----|-------|
| P1 | Aucune fusion sur `main` sans pull request. |
| P2 | Au moins 1 relecture approuvée, par une personne différente de l'auteur de la PR (séparation des tâches). |
| P3 | La CI doit être verte avant fusion. |
| P4 | Aucune alerte CodeQL ou Dependabot de sévérité Critique ou Élevée ouverte. |
| P5 | Licences : uniquement MIT, Apache-2.0, BSD. |
| P6 | Déploiement production uniquement via `deploy-prod.yml`, par paliers 5 % -> 25 % -> 50 % -> 100 %. |
| P7 | Fenêtre de changement : lundi-jeudi, 09h-17h (heure de Paris). |
| P8 | Rollback automatique si error_rate > 1 % ou latency_p95 > 300 ms. |
