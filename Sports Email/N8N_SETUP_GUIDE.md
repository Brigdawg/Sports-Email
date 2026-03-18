# n8n Setup Guide for Your Sports Digest Email

## Complete Step-by-Step Instructions

---

## STEP 1: Install n8n

### 1.1 Install Node.js (if needed)
In Terminal:
```bash
brew install node
```

### 1.2 Install n8n globally
```bash
npm install -g n8n
```

Wait for installation to complete (takes 2-3 minutes).

---

## STEP 2: Start n8n

In Terminal:
```bash
n8n start
```

**Important Notes:**
- Your browser should open automatically to `http://localhost:5678`
- If not, manually go to: `http://localhost:5678`
- **Keep Terminal open!** n8n runs in Terminal - closing it will stop n8n
- To stop n8n later: Press `Ctrl + C` in Terminal

---

## STEP 3: Create Your n8n Account

1. You'll see a welcome screen
2. Enter:
   - **Email**: (any email, just for your local login)
   - **Password**: (create a password)
3. Click **"Get Started"** or **"Sign Up"**

**Note:** This account is LOCAL only - stored on your Mac, not in the cloud.

---

## STEP 4: Import the Workflow

1. In n8n, click **"Workflows"** in the left sidebar
2. Click the **"+"** button to create new workflow
3. In the top-right, click the **three dots (⋮)** menu
4. Select **"Import from File"**
5. Navigate to: `/path/to/sports-email/`
6. Select **`n8n-workflow-with-email.json`**
7. Click **"Open"**

You should now see a workflow with 4 nodes connected in a line.

---

## STEP 5: Set Up Gmail Credentials in n8n

This is the KEY step - n8n handles Gmail authentication better than Python.

### 5.1 Click on the "Send Email" Node
- It's the last (rightmost) node in the workflow
- Click on it to open its settings

### 5.2 Configure Credentials
You'll see a red warning: "Please add credentials"

1. Click the **"Credential to connect with"** dropdown
2. Click **"+ Create New Credential"**
3. You'll see fields for:
   - **User**: `your@email.com`
   - **Password**: `gede bxgw tszr xfxj` (your App Password)
   - **Host**: `smtp.gmail.com`
   - **Port**: `587`
   - **SSL/TLS**: Toggle to **ON**

4. Click **"Save"** at the bottom

### 5.3 Configure the Email Node
Now fill in the email details:

- **From Email**: `your@email.com`
- **To Email**: `your@email.com, your@email.com`
- **Subject**: Keep as is (it will say "Your Sports Digest - [Date]")
- **Email Type**: Select **"HTML"**
- **Message**: Keep as `={{ $json.stdout }}`

Click **"Back to canvas"** (or the X)

---

## STEP 6: Configure the Schedule

### 6.1 Click on "Daily at 7 AM" Node (First node on the left)

You'll see:
- **Trigger Interval**: Click to expand
- **Mode**: Should be "Cron"
- **Expression**: Should be `0 7 * * *` (means 7 AM daily)

**Want a different time?** Use these:
- `0 8 * * *` = 8 AM daily
- `30 6 * * *` = 6:30 AM daily
- `0 18 * * *` = 6 PM daily
- `0 7 * * 1-5` = 7 AM weekdays only

---

## STEP 7: Test the Workflow

### 7.1 Manual Test First

**IMPORTANT:** Before activating, let's test it manually:

1. Click the **"Daily at 7 AM"** node (first node)
2. At the bottom of the settings panel, click **"Execute Node"**
3. Watch the workflow run through all 4 nodes
4. You should see:
   - Green checkmarks on each node
   - "Run Sports Aggregator" fetches news
   - "Read Generated HTML" loads the email
   - "Send Email" sends it to your inbox

5. **Check your email!** You should have "Your Sports Digest" in your inbox

### 7.2 If Test Fails

**Problem: "Send Email" node fails**
- Double-check the credentials (Step 5.2)
- Make sure you used the App Password, not your regular Gmail password
- Try changing Port to `465` and SSL/TLS to ON

**Problem: "Run Sports Aggregator" fails**
- Check that the path is correct: `/path/to/sports-email/`
- Make sure `sports_news_aggregator.py` exists in that folder

---

## STEP 8: Activate for Daily Delivery

Once the test works:

1. Click **"Save"** button (top-right)
2. Toggle the **"Active"** switch (top-right) to **ON** (turns blue/green)
3. That's it! ✅

The workflow will now run automatically every day at 7 AM.

---

## STEP 9: Keep n8n Running

### Option A: Keep Terminal Open (Simple but not ideal)
- Just leave Terminal running with n8n
- **Downside:** If you close Terminal or restart your Mac, n8n stops

### Option B: Run n8n in Background (Better)

Stop n8n (press `Ctrl + C` in Terminal), then restart it in the background:

```bash
n8n start > ~/n8n.log 2>&1 &
```

### Option C: Run n8n as a Service (Best - Auto-starts on Mac boot)

Create a Launch Agent so n8n starts automatically when you boot your Mac:

1. Create the launch agent file:
```bash
nano ~/Library/LaunchAgents/com.n8n.plist
```

2. Paste this content:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.n8n</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/local/bin/n8n</string>
        <string>start</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
    <key>StandardOutPath</key>
    <string>~/n8n.log</string>
    <key>StandardErrorPath</key>
    <string>~/n8n_error.log</string>
</dict>
</plist>
```

3. Save (press `Ctrl + O`, Enter, then `Ctrl + X`)

4. Load it:
```bash
launchctl load ~/Library/LaunchAgents/com.n8n.plist
```

Now n8n will:
- Start automatically when your Mac boots
- Restart automatically if it crashes
- Run in the background always

---

## Managing Your Workflow

### Access n8n Dashboard
Anytime n8n is running, go to: `http://localhost:5678`

### Check if n8n is Running
```bash
ps aux | grep n8n
```

### Stop n8n
If running in Terminal: Press `Ctrl + C`
If running as service:
```bash
launchctl unload ~/Library/LaunchAgents/com.n8n.plist
```

### View Execution History
1. In n8n, click **"Executions"** in left sidebar
2. See all past runs, success/failures, execution time

### Change Delivery Time
1. Open workflow in n8n
2. Click "Daily at 7 AM" node
3. Change the cron expression
4. Click "Save"

### Pause Emails Temporarily
- Toggle the **"Active"** switch to OFF
- Toggle back ON when you want to resume

---

## Troubleshooting

### n8n won't start
```bash
npm install -g n8n@latest
```

### Can't access localhost:5678
- Make sure n8n is running (check Terminal)
- Try: `http://127.0.0.1:5678` instead

### Email not sending
- Check the "Send Email" credentials
- Make sure you're using the Gmail App Password: `gede bxgw tszr xfxj`
- Try port 465 with SSL instead of 587

### Workflow not running automatically
- Make sure the "Active" toggle is ON
- Check the schedule is correct
- View "Executions" tab to see if there were any errors

---

## Summary

✅ **What you did:**
1. Installed n8n
2. Imported the workflow
3. Set up Gmail credentials (much easier in n8n!)
4. Activated daily schedule

✅ **What happens now:**
- Every day at 7 AM, n8n will:
  1. Run your Python script
  2. Fetch latest sports news
  3. Generate the email
  4. Send it to both your email addresses

✅ **Benefits of n8n:**
- Visual interface to see what's happening
- Better Gmail integration (no Python errors!)
- Can add more features later (SMS, Slack, etc.)
- Execution history to troubleshoot issues

---

**You're all set! Welcome to Your Sports Digest! 🏈**












