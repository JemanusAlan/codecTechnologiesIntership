from celery import Celery

app = Celery(
    "scraper",
    broker="redis://localhost:6379/0"
)

app.conf.beat_schedule = {
    "scrape-every-5-minutes": {
        "task": "tasks.run_scraper",
        "schedule": 300.0
    }
}

app.conf.timezone = "Asia/Kolkata"