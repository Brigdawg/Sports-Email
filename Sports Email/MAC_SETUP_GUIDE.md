# Mac Setup Guide - Your Sports Digest Automated Email

## Complete Step-by-Step Instructions for macOS

---

## STEP 1: Install Python Dependencies

### 1.1 Open Terminal
- Press `Cmd + Space` to open Spotlight
- Type "Terminal" and press Enter
- A Terminal window will open

### 1.2 Navigate to Your Project Folder
In Terminal, type this command and press Enter:
```bash
cd "/path/to/sports-email"
```

### 1.3 Install Required Packages
Copy and paste this command into Terminal and press Enter:
```bash
pip3 install feedparser requests python-dateutil
```

Wait for installation to complete (you'll see "Successfully installed..." messages).

---

## STEP 2: Set Up Gmail App Password (REQUIRED for Gmail)

### 2.1 Enable 2-Factor Authentication on Gmail
1. Go to: https://myaccount.google.com/security
2. Click on "2-Step Verification"
3. Follow the prompts to enable it (if not already enabled)

### 2.2 Create App Password
1. Go to: https://myaccount.google.com/apppasswords
   - OR: Google Account → Security → scroll down to "2-Step Verification" → "App passwords"
2. You may need to sign in again
3. In the "Select app" dropdown, choose "Mail"
4. In the "Select device" dropdown, choose "Mac"
5. Click "Generate"
6. A 16-character password will appear (example: `abcd efgh ijkl mnop`)
7. **IMPORTANT**: Copy this password - you'll need it in the next step
8. Click "Done"

---

## STEP 3: Configure Your Email Settings

### 3.1 Open the Config File
In Terminal (still in your Sports Email folder), type:
```bash
open -a TextEdit config.json
```

### 3.2 Edit the Configuration
You'll see a file that looks like this. Replace the placeholder values:

```json
{
  "email": {
    "sender_email": "your_email@gmail.com",          ← Replace with YOUR Gmail
    "receiver_emails": ["recipient@example.com"],     ← Replace with who receives the email
    "smtp_server": "smtp.gmail.com",                  ← Leave as is for Gmail
    "smtp_port": 587,                                 ← Leave as is
    "password": "your_app_password_here"              ← Paste the 16-char password from Step 2.2
  },
  "settings": {
    "max_stories_per_league": 3,
    "news_age_hours": 24,
    "leagues": [
      "NCAA Football",
      "NCAA Basketball",
      "NFL",
      "NBA",
      "MLB"
    ]
  }
}
```

**Example of completed config:**
```json
{
  "email": {
    "sender_email": "your@email.com",
    "receiver_emails": ["your@email.com"],
    "smtp_server": "smtp.gmail.com",
    "smtp_port": 587,
    "password": "abcd efgh ijkl mnop"
  },
  "settings": {
    "max_stories_per_league": 3,
    "news_age_hours": 24,
    "leagues": [
      "NCAA Football",
      "NCAA Basketball",
      "NFL",
      "NBA",
      "MLB"
    ]
  }
}
```

### 3.3 Save the File
- Press `Cmd + S` to save
- Close TextEdit

---

## STEP 4: Test the Script

### 4.1 Run a Test
In Terminal, run:
```bash
python3 sports_news_aggregator.py
```

### 4.2 What to Expect
You should see output like:
```
============================================================
Starting Sports News Aggregator
============================================================
Fetching sports news...
Fetching NCAA Football news from ESPN...
Fetching NCAA Basketball news from ESPN...
...
Sending email to your@email.com...
Email sent successfully!
============================================================
Sports News Aggregator completed!
============================================================
```

### 4.3 Check Your Email
- Open your email inbox
- Look for "Your Sports Digest - [Today's Date]"
- Open it to see your formatted sports newsletter!

**If you got an error instead**, see the "Troubleshooting" section at the bottom.

---

## STEP 5: Automate Daily Delivery

Now you have 3 options. **I recommend Option A (easiest)** or **Option C (most user-friendly)**.

---

### ✅ OPTION A: Cron (Simplest - Command Line)

This will run the script automatically every day at 7 AM.

#### A.1 Open Crontab Editor
In Terminal, type:
```bash
crontab -e
```

#### A.2 Add the Cron Job
- Press `i` to enter "insert mode" (you can now type)
- Paste this line (change the time if you want):

```bash
0 7 * * * cd "/path/to/sports-email" && /usr/bin/python3 sports_news_aggregator.py >> ~/sports_email.log 2>&1
```

**Time Options:**
- `0 7 * * *` = 7:00 AM daily
- `0 8 * * *` = 8:00 AM daily
- `30 6 * * *` = 6:30 AM daily
- `0 18 * * *` = 6:00 PM daily
- `0 7 * * 1-5` = 7:00 AM weekdays only

#### A.3 Save and Exit
- Press `Esc`
- Type `:wq` and press Enter
- You should see: "crontab: installing new crontab"

#### A.4 Verify It's Scheduled
```bash
crontab -l
```
You should see your scheduled job listed.

**Done!** Your email will now arrive daily at 7 AM automatically.

---

### ✅ OPTION B: macOS Launch Agent (Most Reliable)

This is macOS's native scheduling system - more reliable than cron.

#### B.1 Create Launch Agent File
In Terminal, type:
```bash
nano ~/Library/LaunchAgents/com.yourname.sportsemail.plist
```

#### B.2 Paste This Content
Copy and paste this entire block:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.yourname.sportsemail</string>
    
    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/python3</string>
        <string>/path/to/sports-email/sports_news_aggregator.py</string>
    </array>
    
    <key>StartCalendarInterval</key>
    <dict>
        <key>Hour</key>
        <integer>7</integer>
        <key>Minute</key>
        <integer>0</integer>
    </dict>
    
    <key>WorkingDirectory</key>
    <string>/path/to/sports-email</string>
    
    <key>StandardOutPath</key>
    <string>~/sports_email.log</string>
    
    <key>StandardErrorPath</key>
    <string>~/sports_email_error.log</string>
</dict>
</plist>
```

**To change the time**, edit the Hour value:
- `<integer>7</integer>` = 7 AM
- `<integer>8</integer>` = 8 AM
- `<integer>18</integer>` = 6 PM

#### B.3 Save and Exit
- Press `Ctrl + O` (to write/save)
- Press Enter (confirm filename)
- Press `Ctrl + X` (to exit)

#### B.4 Load the Launch Agent
```bash
launchctl load ~/Library/LaunchAgents/com.yourname.sportsemail.plist
```

#### B.5 Verify It's Running
```bash
launchctl list | grep yourname
```
You should see: `com.yourname.sportsemail`

**Done!** Your email will now be sent daily at 7 AM.

#### B.6 (Optional) Test It Immediately
```bash
launchctl start com.yourname.sportsemail
```

---

### ✅ OPTION C: Use a Mac App (Most User-Friendly)

If you prefer a visual interface instead of Terminal commands:

#### C.1 Download and Install "Cron Jobs" App
1. Open App Store
2. Search for "Cron Jobs" (by MZBerger) - it's FREE
3. Click "Get" and install it

#### C.2 Set Up Your Job
1. Open the "Cron Jobs" app
2. Click the "+" button to add a new job
3. Fill in:
   - **Name**: Your Sports Digest Email
   - **Command**: `/usr/bin/python3 "/path/to/sports-email/sports_news_aggregator.py"`
   - **Schedule**: Click the time picker and select "7:00 AM" and "Every Day"
4. Click "Save"
5. Make sure the toggle switch is ON (green)

**Done!** The app will handle running your script daily.

---

### ✅ OPTION D: n8n (Most Powerful - For Advanced Users)

n8n gives you a visual workflow builder with tons of extra features.

#### D.1 Install n8n
First, install Node.js if you don't have it:
```bash
brew install node
```

Then install n8n:
```bash
npm install -g n8n
```

#### D.2 Start n8n
```bash
n8n start
```

Your browser will open to `http://localhost:5678`

#### D.3 Create Account
- Set up a username and password (only stored locally)

#### D.4 Import the Workflow
1. Click "Workflows" in the left sidebar
2. Click the "⋮" menu (three dots)
3. Select "Import from File"
4. Navigate to `/path/to/sports-email/`
5. Select `n8n-workflow.json`
6. Click "Open"

#### D.5 Activate the Workflow
1. The workflow will open automatically
2. You'll see two nodes: "Schedule Trigger" and "Run Sports Aggregator"
3. Click the toggle switch in the top-right to "Active" (turns green)

#### D.6 (Optional) Test It Now
1. Click on the "Schedule Trigger" node
2. Click "Execute Node" at the bottom
3. Check your email!

**Done!** n8n will now run your sports email daily at 7 AM.

---

## Troubleshooting

### Problem: "Authentication failed" or "Username and Password not accepted"
**Solution**: You're probably using your regular Gmail password. You MUST use an App Password from Step 2.

### Problem: "No module named 'feedparser'"
**Solution**: Install dependencies again:
```bash
pip3 install feedparser requests python-dateutil
```

### Problem: "Permission denied"
**Solution**: Make the script executable:
```bash
chmod +x "/path/to/sports-email/sports_news_aggregator.py"
```

### Problem: Cron job not running
**Solution**: 
1. Give Terminal "Full Disk Access":
   - System Preferences → Security & Privacy → Privacy tab
   - Click "Full Disk Access" in left sidebar
   - Click the lock icon and enter your password
   - Click "+" and add "Terminal"
   
2. Check the log file for errors:
```bash
cat ~/sports_email.log
```

### Problem: Email not arriving
**Solution**:
1. Check spam folder
2. Run the script manually to see error messages:
```bash
cd "/path/to/sports-email"
python3 sports_news_aggregator.py
```
3. If it saves to HTML file instead, your email config is wrong

### Problem: Want to change the delivery time
**Cron**: Edit with `crontab -e` and change the hour number
**Launch Agent**: Edit the plist file and change the `<integer>7</integer>` value
**n8n**: Click the Schedule Trigger node and modify the time

---

## Managing Your Automated Email

### To Stop the Daily Email:

**If using Cron:**
```bash
crontab -e
```
Delete the line or add `#` at the start to comment it out

**If using Launch Agent:**
```bash
launchctl unload ~/Library/LaunchAgents/com.yourname.sportsemail.plist
```

**If using n8n:**
Click the toggle switch to turn the workflow OFF

### To Restart It:

**Cron:** Remove the `#` from `crontab -e`

**Launch Agent:**
```bash
launchctl load ~/Library/LaunchAgents/com.yourname.sportsemail.plist
```

**n8n:** Turn the toggle back ON

### To View Logs:
```bash
cat ~/sports_email.log
```

---

## Summary

**Easiest**: Option A (Cron) - Just add one line to crontab  
**Most Reliable**: Option B (Launch Agent) - Native macOS scheduling  
**Most User-Friendly**: Option C (Cron Jobs App) - Visual interface  
**Most Powerful**: Option D (n8n) - Advanced workflow automation  

**My recommendation**: Start with **Option A (Cron)** - it's simple and works great!

---

**You're all set! You'll get Your Sports Digest delivered to your inbox every morning! 🏈**












