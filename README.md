# 🎯 Automated Job Search Assistant

This is a lightweight Python-based job search tool tailored for senior professionals seeking remote or hybrid leadership roles in transformation, strategy, PMO, and AI-related positions.

It pulls job postings from the [Remotive API](https://remotive.io/api-documentation), filters them based on custom keywords and locations, and outputs a CSV file with matching results — posted within the last 24 hours.

---

## 🔧 Features

- ✅ Pulls jobs from a free, remote-friendly job board (Remotive)
- ✅ Filters by posting **freshness** (within the last 24 hours)
- ✅ Matches **custom keywords** (e.g., "VP", "Strategic Initiatives", "AI Program Manager")
- ✅ Supports **location preferences** (e.g., "Remote", "Tampa", "Hybrid")
- ✅ Outputs matching jobs to a dated CSV file
- ✅ Can be **scheduled to run daily** with `cron` or Windows Task Scheduler
- ✅ Easy to customize via a simple YAML config file

---

## 📁 Project Structure

job_search/
├── config.yaml # Editable list of keywords and location preferences
├── job_finder.py # Main script to fetch, filter, and save job postings
└── results/ # Output folder for filtered job listings (CSV)
    └── jobs_<date>.csv

---

## ⚙️ Setup Instructions

### 1. Clone the Repo

```bash
git clone https://github.com/your-username/job-search-assistant.git
cd job-search-assistant

pip install -r requirements.txt
