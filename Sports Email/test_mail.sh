#!/bin/bash
# Test script to verify Mail.app AppleScript automation works
# Replace the address below with your own email address before running

osascript <<EOF
tell application "Mail"
    activate
    set newMessage to make new outgoing message with properties {subject:"Test from Terminal", visible:true}
    tell newMessage
        set content to "This is a test email to verify Mail.app automation works!"
        make new to recipient at end of to recipients with properties {address:"your@email.com"}
    end tell
    activate
end tell
EOF

echo "Test email created in Mail.app - check if you can see it!"
