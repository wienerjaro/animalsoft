# RSS Feeder – curated article digests

Django + Celery + Docker Compose stack.  
Seed, migrate, run – **one command**.

## Features
- Add / manage RSS news sources via Django admin  
- Automatic article fetching every 15 min (Celery Beat) + manual button  
- Idempotent tasks – no duplicate articles (link-based guard)  
- Create editorial digests and pick articles through admin UI  
- Full Docker Compose setup (PostgreSQL, Redis, worker, beat)

## One-command start
```bash
git clone https://github.com/wienerjaro/animalsoft.git
cd rss_feeder
./install-stack.sh   # installs Docker, Python 3.12, Poetry (Ubuntu/Debian)
./start.sh           # builds & runs full stack
# http://localhost:8000/admin (admin/admin)
