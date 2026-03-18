#!/bin/bash
# Complete automation script: Fetch news and send email via SendGrid
# Usage: ./run_and_send.sh
# Requires: SENDGRID_API_KEY environment variable set

cd "$(dirname "$0")"

# Step 1: Run the sports news aggregator
echo "📰 Fetching sports news..."
python3 sports_news_aggregator.py

# Step 2: Send email via SendGrid
# Replace the email addresses below with your own sender and recipient addresses
echo "📧 Sending email via SendGrid..."
python3 send_via_sendgrid.py "sports_digest_latest.html" "sender@yourdomain.com" "recipient@example.com"

echo "✅ Done! Check your inbox for your Sports Digest!"
