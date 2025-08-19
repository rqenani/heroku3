# Heroku — Paketë gati (pa ndryshime të tjera)

Ky projekt është **gati për deploy në Heroku** siç është. Thjesht ngarko këta skedarë në **root** të projektit (ose përdori si repo të veçantë).

Përmbajtja:
- `app.py` – FastAPI me `GET /` dhe `GET /health`
- `Procfile` – starton uvicorn: `app:app`
- `.python-version` – 3.11 (sipas kërkesës së Heroku-24)
- `requirements.txt` – varësitë minimale

## Deploy me CLI (më i shpejti)
```bash
heroku login
heroku create qenani-fastapi --region eu
git add .
git commit -m "heroku final pack"
git push heroku HEAD:main
heroku ps:scale web=1
heroku open
# test:
# https://<emri>.herokuapp.com/health
```

## Deploy nga GitHub (pa CLI)
1) Ngarko këta 4 skedarë në **root** të repo-s në GitHub (Add file → Upload files → Commit).
2) Heroku Dashboard → Create app → **Connect to GitHub** → zgjidh repo-n → **Deploy Branch**.
3) Hap aplikacionin → provo `/` dhe `/health`.

## Shënim për DB
Heroku ka filesystem **ephemeral**. Për prodhim:
- shto add-on **Heroku Postgres** *ose*
- vendos një `DATABASE_URL` (p.sh. Neon/Supabase) te **Settings → Config Vars**.
```
