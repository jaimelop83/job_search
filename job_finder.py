import requests
import datetime
import yaml
import os
import csv
from dateutil import parser

# Load config
with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)

KEYWORDS = [kw.lower() for kw in config["keywords"]]
LOCATIONS = [loc.lower() for loc in config["location_preference"]]
MAX_HOURS = 24

def fetch_remotive_jobs():
    url = "https://remotive.io/api/remote-jobs"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json().get("jobs", [])
    return []

def is_recent(post_date):
    try:
        post_time = parser.parse(post_date)
        age = datetime.datetime.utcnow() - post_time.replace(tzinfo=None)
        return age.total_seconds() <= MAX_HOURS * 3600
    except Exception:
        return False

def matches_keywords(text):
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in KEYWORDS)

def matches_location(location_text):
    return any(loc in location_text.lower() for loc in LOCATIONS)

def filter_jobs(jobs):
    filtered = []
    for job in jobs:
        if not is_recent(job["publication_date"]):
            continue
        title = job.get("title", "")
        desc = job.get("description", "")
        location = job.get("candidate_required_location", "")
        if matches_keywords(title) or matches_keywords(desc):
            if matches_location(location):
                filtered.append({
                    "title": title,
                    "company": job.get("company_name", ""),
                    "location": location,
                    "type": job.get("job_type", ""),
                    "url": job.get("url", ""),
                    "posted": job.get("publication_date", "")
                })
    return filtered

def save_results(jobs):
    if not jobs:
        print("No matching jobs found.")
        return

    os.makedirs("results", exist_ok=True)
    date_str = datetime.datetime.now().strftime("%Y-%m-%d")
    filename = f"results/jobs_{date_str}.csv"
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=jobs[0].keys())
        writer.writeheader()
        writer.writerows(jobs)
    print(f"Saved {len(jobs)} job(s) to {filename}")

def main():
    print("Fetching jobs from Remotive...")
    jobs = fetch_remotive_jobs()
    print(f"Found {len(jobs)} jobs. Filtering...")
    filtered = filter_jobs(jobs)
    print(f"{len(filtered)} jobs matched your filters.")
    save_results(filtered)

if __name__ == "__main__":
    main()
