
# TP2 - Application FastAPI

Première application Python avec FastAPI exposant une route GET `/`.

## 1. Lancer l'application

Installer les dépendances :

```bash
pip install -r requirements.txt
```

Lancer le serveur :

```bash
uvicorn main:app --reload
```

## 2. Tester l'application

Ouvrir http://127.0.0.1:8000/ dans un navigateur.

Résultat attendu :

```json
{
  "message": "it works !"
}
```

On peut également tester l'application via la documentation interactive :
http://127.0.0.1:8000/docs

Cliquer sur `GET /`, puis `Try it out` et `Execute`.
La réponse doit avoir le statut HTTP `200 OK`.

## Architecture DevSecOps

Le workflow exécute Pytest et Pylint, puis les contrôles de sécurité Semgrep, Trivy et OWASP ZAP.

- Semgrep (SAST) analyse le code avec les règles Python, Security Audit et OWASP Top 10. L'option --error bloque l'exécution si une règle trouve un problème. Le fichier vuln_test.py est volontairement vulnérable; son ajout au dépôt fait échouer Semgrep et permet de démontrer la protection.
- Trivy analyse l'image Docker et fait échouer le job lorsqu'il détecte une vulnérabilité HIGH ou CRITICAL.
- OWASP ZAP Baseline teste l'API démarrée sur le port 8080. Le rapport HTML est publié dans l'artefact rapport-zap du workflow GitHub Actions.

### Consulter les rapports

Dans GitHub, ouvrir Actions, choisir l'exécution puis consulter les journaux des jobs sast-semgrep, scan-trivy et dast-zap. Les rapports de tests et ZAP sont téléchargeables dans la section Artifacts.

### Tests et scans en local (PowerShell)

Depuis la racine du projet, installer les dépendances avec :
python -m pip install -r requirements.txt pytest-cov pylint semgrep

Exécuter ensuite Pytest, Pylint et Semgrep :
pytest -v --junitxml=report.xml --cov=. --cov-report=term --cov-report=xml:coverage.xml
pylint main.py
semgrep --config=p/python --config=p/security-audit --config=p/owasp-top-ten --error .

Semgrep doit signaler vuln_test.py lorsqu'il est suivi par Git; c'est un échec volontaire pour la démonstration. Pour une exécution entièrement verte, retirer ce fichier de la branche analysée après la démonstration.

Construire puis analyser l'image :
docker build --no-cache -t rawaa03/tp3 .
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock -v trivy-cache:/root/.cache/ aquasec/trivy image --severity CRITICAL,HIGH --exit-code 1 rawaa03/tp3

Lancer l'API sur le port local 8080, attendre 10 secondes, puis lancer ZAP depuis le conteneur :
docker run -d --name tp3-api -p 8080:8080 rawaa03/tp3
Start-Sleep -Seconds 10
docker run --rm --add-host=host.docker.internal:host-gateway -v $((Get-Location).Path):/zap/wrk/:rw ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://host.docker.internal:8080 -r rapport-zap.html
docker stop tp3-api
