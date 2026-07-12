from celery_app import app
from scraper import scrape_website


@app.task
def run_scraper():
    scrape_website()