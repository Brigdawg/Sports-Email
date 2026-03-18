#!/bin/bash
# Send email using macOS Mail.app via AppleScript
# This script sends the sports digest HTML email

HTML_FILE="$1"
SUBJECT="$2"
TO_EMAIL="$3"

# Read the HTML content
HTML_CONTENT=$(cat "$HTML_FILE")

# Use AppleScript to send email via Mail.app
osascript <<EOF
tell application "Mail"
    set theMessage to make new outgoing message with properties {subject:"$SUBJECT", visible:false}
    tell theMessage
        set html content to "$HTML_CONTENT"
        make new to recipient at end of to recipients with properties {address:"$TO_EMAIL"}
        send
    end tell
end tell
EOF

echo "Email sent successfully via Mail.app!"











