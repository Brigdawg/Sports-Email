#!/usr/bin/env python3
"""
Sports News Aggregator - Daily Email with Top Sports News
Fetches news from ESPN, Yahoo Sports, and other major outlets
Filters for: NCAA Football, NCAA Basketball, NFL, NBA, MLB
"""

import feedparser
import requests
from datetime import datetime, timedelta
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import smtplib
import os
from typing import List, Dict
import json
from collections import defaultdict


class SportsNewsAggregator:
    """Aggregates sports news from multiple sources"""
    
    # RSS Feeds for major sports outlets
    RSS_FEEDS = {
        'ESPN': {
            'NFL': 'https://www.espn.com/espn/rss/nfl/news',
            'NCAA Football': 'https://www.espn.com/espn/rss/ncf/news',
            'NBA': 'https://www.espn.com/espn/rss/nba/news',
            'MLB': 'https://www.espn.com/espn/rss/mlb/news',
            'Fantasy Football': 'https://www.espn.com/espn/rss/fantasy/news'
        },
        'Yahoo Sports': {
            'NFL': 'https://sports.yahoo.com/nfl/rss.xml',
            'NCAA Football': 'https://sports.yahoo.com/ncaaf/rss.xml',
            'NBA': 'https://sports.yahoo.com/nba/rss.xml',
            'MLB': 'https://sports.yahoo.com/mlb/rss.xml',
            'Fantasy Football': 'https://sports.yahoo.com/fantasy/rss.xml'
        },
        'CBS Sports': {
            'NFL': 'https://www.cbssports.com/rss/headlines/nfl/',
            'NCAA Football': 'https://www.cbssports.com/rss/headlines/college-football/',
            'NBA': 'https://www.cbssports.com/rss/headlines/nba/',
            'MLB': 'https://www.cbssports.com/rss/headlines/mlb/',
            'Fantasy Football': 'https://www.cbssports.com/rss/headlines/fantasy-football/'
        }
    }
    
    LEAGUES = ['NFL', 'NCAA Football', 'NBA', 'MLB', 'Fantasy Football']
    
    def __init__(self, config_path='config.json'):
        """Initialize aggregator with config"""
        self.config = self._load_config(config_path)
        self.news_items = defaultdict(list)
        
    def _load_config(self, config_path: str) -> Dict:
        """Load configuration from JSON file"""
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                return json.load(f)
        return {}
    
    def fetch_news(self) -> Dict[str, List[Dict]]:
        """Fetch news from all configured RSS feeds"""
        print("Fetching sports news...")
        
        for source, leagues in self.RSS_FEEDS.items():
            for league, feed_url in leagues.items():
                try:
                    print(f"Fetching {league} news from {source}...")
                    feed = feedparser.parse(feed_url)
                    
                    for entry in feed.entries[:5]:  # Get top 5 from each source
                        news_item = {
                            'title': entry.get('title', ''),
                            'link': entry.get('link', ''),
                            'summary': entry.get('summary', entry.get('description', '')),
                            'published': entry.get('published', ''),
                            'source': source,
                            'league': league
                        }
                        
                        # Only add if published in last 24 hours
                        if self._is_recent(entry):
                            self.news_items[league].append(news_item)
                            
                except Exception as e:
                    print(f"Error fetching {league} from {source}: {str(e)}")
        
        return self.news_items
    
    def _is_recent(self, entry: Dict, hours: int = 24) -> bool:
        """Check if news item is from the last N hours"""
        try:
            if hasattr(entry, 'published_parsed') and entry.published_parsed:
                published_date = datetime(*entry.published_parsed[:6])
                cutoff_date = datetime.now() - timedelta(hours=hours)
                return published_date >= cutoff_date
        except:
            pass
        return True  # Include if we can't determine date
    
    def get_top_stories(self, max_per_league: int = 2) -> Dict[str, List[Dict]]:
        """Get top stories for each league, deduplicated"""
        top_stories = {}
        
        for league in self.LEAGUES:
            stories = self.news_items.get(league, [])
            
            # Deduplicate by title similarity
            unique_stories = []
            seen_titles = set()
            
            for story in stories:
                title_key = story['title'].lower()[:50]  # First 50 chars
                if title_key not in seen_titles:
                    seen_titles.add(title_key)
                    unique_stories.append(story)
            
            # Sort by recency and take top N
            top_stories[league] = unique_stories[:max_per_league]
        
        return top_stories
    
    def generate_html_email(self, stories: Dict[str, List[Dict]]) -> str:
        """Generate HTML email content"""
        today = datetime.now().strftime('%A, %B %d, %Y')
        
        # Color scheme for each league
        league_colors = {
            'NFL': {'gradient': 'linear-gradient(135deg, #d01e3c 0%, #ef4444 100%)', 'accent': '#dc2626', 'emoji': '🏈'},
            'NCAA Football': {'gradient': 'linear-gradient(135deg, #f97316 0%, #fb923c 100%)', 'accent': '#ea580c', 'emoji': '🎓'},
            'NBA': {'gradient': 'linear-gradient(135deg, #7c3aed 0%, #a78bfa 100%)', 'accent': '#7c3aed', 'emoji': '🏀'},
            'MLB': {'gradient': 'linear-gradient(135deg, #0891b2 0%, #06b6d4 100%)', 'accent': '#0891b2', 'emoji': '⚾'},
            'Fantasy Football': {'gradient': 'linear-gradient(135deg, #059669 0%, #10b981 100%)', 'accent': '#059669', 'emoji': '⚡'}
        }
        
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <style>
                body {{
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
                    max-width: 800px;
                    margin: 0 auto;
                    padding: 20px;
                    background: linear-gradient(180deg, #f0f9ff 0%, #e0f2fe 100%);
                }}
                .header {{
                    background: linear-gradient(135deg, #1e293b 0%, #334155 50%, #1e40af 100%);
                    color: white;
                    padding: 30px 20px;
                    border-radius: 16px;
                    margin-bottom: 25px;
                    text-align: center;
                    box-shadow: 0 10px 25px rgba(0,0,0,0.15);
                }}
                .header h1 {{
                    margin: 0;
                    font-size: 36px;
                    font-weight: 800;
                    letter-spacing: -0.5px;
                    text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
                }}
                .header p {{
                    margin: 10px 0 0 0;
                    font-size: 16px;
                    opacity: 0.95;
                    font-weight: 500;
                }}
                .league-section {{
                    background: white;
                    padding: 0;
                    margin-bottom: 20px;
                    border-radius: 12px;
                    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                    overflow: hidden;
                    border: 2px solid #e5e7eb;
                }}
                .league-header {{
                    padding: 18px 20px;
                    margin: 0;
                }}
                .league-title {{
                    font-size: 24px;
                    font-weight: 800;
                    margin: 0;
                    color: white;
                    text-shadow: 1px 1px 3px rgba(0,0,0,0.2);
                    display: flex;
                    align-items: center;
                    gap: 10px;
                }}
                .league-content {{
                    padding: 20px;
                }}
                .news-item {{
                    margin-bottom: 18px;
                    padding: 16px;
                    background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
                    border-radius: 8px;
                    border-left: 4px solid #cbd5e1;
                    transition: all 0.3s ease;
                }}
                .news-item:last-child {{
                    margin-bottom: 0;
                }}
                .news-item:hover {{
                    transform: translateX(4px);
                    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
                }}
                .news-title {{
                    font-size: 17px;
                    font-weight: 700;
                    margin: 0 0 10px 0;
                    line-height: 1.4;
                }}
                .news-title a {{
                    color: #1e293b;
                    text-decoration: none;
                }}
                .news-title a:hover {{
                    color: #3b82f6;
                    text-decoration: underline;
                }}
                .news-summary {{
                    color: #475569;
                    font-size: 14px;
                    margin: 0 0 10px 0;
                    line-height: 1.6;
                }}
                .news-meta {{
                    font-size: 12px;
                    color: #94a3b8;
                    font-weight: 600;
                    text-transform: uppercase;
                    letter-spacing: 0.5px;
                }}
                .no-news {{
                    color: #94a3b8;
                    font-style: italic;
                    padding: 10px;
                }}
                .footer {{
                    text-align: center;
                    margin-top: 30px;
                    padding: 20px;
                    font-size: 13px;
                    color: #64748b;
                    background: white;
                    border-radius: 12px;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.05);
                }}
                .footer p {{
                    margin: 5px 0;
                }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🏈 Brigdawg's Sports</h1>
                <p>{today}</p>
            </div>
        """
        
        for league in self.LEAGUES:
            league_stories = stories.get(league, [])
            colors = league_colors.get(league, league_colors['NFL'])
            
            html += f"""
            <div class="league-section">
                <div class="league-header" style="background: {colors['gradient']};">
                    <h2 class="league-title">
                        <span>{colors['emoji']}</span>
                        <span>{league}</span>
                    </h2>
                </div>
                <div class="league-content">
            """
            
            if league_stories:
                for story in league_stories:
                    # Clean summary (remove HTML tags if present)
                    summary = story['summary'][:200] + '...' if len(story['summary']) > 200 else story['summary']
                    
                    html += f"""
                    <div class="news-item" style="border-left-color: {colors['accent']};">
                        <p class="news-title">
                            <a href="{story['link']}" target="_blank">{story['title']}</a>
                        </p>
                        <p class="news-summary">{summary}</p>
                        <p class="news-meta">Source: {story['source']}</p>
                    </div>
                    """
            else:
                html += '<p class="no-news">No recent news available</p>'
            
            html += "</div></div>"
        
        html += """
            <div class="footer">
                <p>This is your daily automated sports news digest.</p>
                <p>News sources: ESPN, Yahoo Sports, CBS Sports</p>
            </div>
        </body>
        </html>
        """
        
        return html
    
    def send_email(self, html_content: str):
        """Send email using SMTP (optional - n8n can handle this too)"""
        email_config = self.config.get('email', {})
        
        sender_email = email_config.get('sender_email')
        receiver_emails = email_config.get('receiver_emails', [])
        smtp_server = email_config.get('smtp_server', 'smtp.gmail.com')
        smtp_port = email_config.get('smtp_port', 587)
        password = email_config.get('password')
        
        if not all([sender_email, receiver_emails, password]):
            print("Email configuration not set - skipping direct email (use n8n for reliable email delivery)")
            return
        
        try:
            # Create message
            message = MIMEMultipart('alternative')
            message['Subject'] = f"Brigdawg's Sports - {datetime.now().strftime('%B %d, %Y')}"
            message['From'] = sender_email
            message['To'] = ', '.join(receiver_emails)
            
            # Attach HTML content
            html_part = MIMEText(html_content, 'html')
            message.attach(html_part)
            
            # Send email
            print(f"Sending email to {', '.join(receiver_emails)}...")
            
            # Try SSL first (port 465), then TLS (port 587)
            try:
                if smtp_port == 465:
                    # Use SSL
                    with smtplib.SMTP_SSL(smtp_server, smtp_port) as server:
                        server.login(sender_email, password)
                        server.sendmail(sender_email, receiver_emails, message.as_string())
                else:
                    # Use TLS
                    with smtplib.SMTP(smtp_server, smtp_port) as server:
                        server.starttls()
                        server.login(sender_email, password)
                        server.sendmail(sender_email, receiver_emails, message.as_string())
                
                print("Email sent successfully!")
            except Exception as smtp_error:
                # If port 587 failed, try port 465 with SSL
                if smtp_port == 587:
                    print("Port 587 failed, trying port 465 with SSL...")
                    with smtplib.SMTP_SSL(smtp_server, 465) as server:
                        server.login(sender_email, password)
                        server.sendmail(sender_email, receiver_emails, message.as_string())
                    print("Email sent successfully!")
                else:
                    raise smtp_error
            
        except Exception as e:
            print(f"Direct email failed: {str(e)}")
            print("No worries - n8n will handle email delivery reliably!")
    
    def _save_to_file(self, html_content: str):
        """Save HTML content to file as backup"""
        # Save with date for archive
        filename = f"sports_digest_{datetime.now().strftime('%Y%m%d')}.html"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"Email content saved to {filename}")
        
        # Also save as "latest" for easy n8n access
        with open('sports_digest_latest.html', 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"Latest version saved to sports_digest_latest.html")
    
    def run(self):
        """Main execution method"""
        print("=" * 60)
        print("Starting Sports News Aggregator")
        print("=" * 60)
        
        # Fetch news from all sources
        self.fetch_news()
        
        # Get top stories
        top_stories = self.get_top_stories(max_per_league=2)
        
        # Generate HTML email
        html_content = self.generate_html_email(top_stories)
        
        # Always save to file (for n8n integration or backup)
        self._save_to_file(html_content)
        
        # Also try to send email directly (if configured)
        self.send_email(html_content)
        
        print("=" * 60)
        print("Sports News Aggregator completed!")
        print("=" * 60)


def main():
    """Main entry point"""
    aggregator = SportsNewsAggregator()
    aggregator.run()


if __name__ == "__main__":
    main()


