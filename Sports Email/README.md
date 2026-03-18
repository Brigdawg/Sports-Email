# Sports Digest — Automated Daily Sports Newsletter

A Python automation tool that aggregates the top sports news from ESPN, Yahoo Sports, and CBS Sports, then delivers a beautifully formatted HTML email digest every morning. Covers NFL, NCAA Football, NBA, MLB, and Fantasy Football.

Built as a personal project to solve a real problem: keeping up with multiple leagues without opening five different apps.

---

## The Problem I Was Solving

As a multi-sport fan, I wanted a single daily email that surfaced the most important stories across all the leagues I follow — without ads, without paywalls, and without needing to visit multiple sites. I also wanted it to be fully automated so it just shows up in my inbox.

---

## How It Works

```
Schedule (cron / n8n)
    └── sports_news_aggregator.py
            ├── Fetch RSS feeds from ESPN, Yahoo Sports, CBS Sports
            ├── Filter for stories published in the last 24 hours
            ├── Deduplicate similar headlines
            ├── Generate a styled HTML email
            └── Send via SMTP or SendGrid API
```

**News sources per league:**
| League | ESPN | Yahoo Sports | CBS Sports |
|---|---|---|---|
| NFL | ✓ | ✓ | ✓ |
| NCAA Football | ✓ | ✓ | ✓ |
| NBA | ✓ | ✓ | ✓ |
| MLB | ✓ | ✓ | ✓ |
| Fantasy Football | ✓ | ✓ | ✓ |

The script pulls the top 5 stories from each source per league, deduplicates by headline similarity, and surfaces the best 2–3 unique stories per section.

---

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.7+ |
| RSS Parsing | `feedparser` |
| HTTP | `requests` |
| Email Delivery | SMTP (Gmail/Outlook) or SendGrid API |
| Scheduling | cron, macOS Launch Agent, or n8n |
| Templating | Pure Python HTML generation |

---

## Setup

**1. Install dependencies:**
```bash
pip install -r requirements.txt
```

**2. Configure email settings** — copy the example config and fill in your credentials:
```bash
cp config.example.json config.json
```
```json
{
  "email": {
    "sender_email": "your_email@gmail.com",
    "receiver_emails": ["you@example.com"],
    "smtp_server": "smtp.gmail.com",
    "smtp_port": 587,
    "password": "your_gmail_app_password"
  }
}
```
> Gmail users: use an [App Password](https://support.google.com/accounts/answer/185833), not your regular password.

**3. Run manually:**
```bash
python3 sports_news_aggregator.py
```

---

## Scheduling (Pick One)

### Option A — cron (simplest)
```bash
crontab -e
# Add: run daily at 7 AM
0 7 * * * cd /path/to/sports-email && python3 sports_news_aggregator.py
```

### Option B — macOS Launch Agent
See `MAC_SETUP_GUIDE.md` for a step-by-step plist configuration.

### Option C — n8n Workflow Automation
Import `n8n-workflow-with-email.json` into n8n for a visual, no-code scheduling setup. See `N8N_SETUP_GUIDE.md`.

---

## SendGrid Integration (Optional)

For more reliable delivery (bypasses Gmail SMTP limits), use the SendGrid sender:

```bash
export SENDGRID_API_KEY="SG.your_key_here"
python3 send_via_sendgrid.py sports_digest_latest.html sender@example.com recipient@example.com
```

The API key is read from the environment variable — never hardcoded.

---

## Output

The script always saves the generated newsletter as `sports_digest_latest.html` (and a dated archive copy) so you can preview it in a browser or serve it via n8n even if email delivery fails.

---

## What I Learned / PM Takeaways

- Designing for reliability: the script degrades gracefully — if an RSS feed is down or email fails, it logs the issue and saves a local copy rather than crashing
- Scheduling trade-offs: evaluated cron vs. Launch Agent vs. n8n based on simplicity, observability, and restart behavior
- The importance of deduplication — without it, the same AP story syndicated to ESPN, Yahoo, and CBS would appear three times per section
- Secrets management: credentials live in a gitignored `config.json` or environment variables, never in source code

---

## Possible Extensions

- Add an unsubscribe/preference link to control which leagues appear
- Integrate with a database to track open rates and click-through on article links
- Add NFL injury reports and fantasy waiver wire recommendations as a dedicated section
- Support for international leagues (Premier League, F1)
