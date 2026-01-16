#!/bin/bash

# Determine directory where the script is located
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$DIR"

# Start Python server in background on port 54321, suppress output
python3 -m http.server 54321 > /dev/null 2>&1 &
SERVER_PID=$!

# Give server a moment to start
sleep 1

# Open Google Chrome in App Mode (no toolbars, dedicated window)
# Using a temp user-data-dir ensures it opens as a new independent instance
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
  --app="http://localhost:54321/index.html" \
  --user-data-dir="/tmp/butterfly_chrome_session" \
  --no-first-run \
  --no-default-browser-check

# When Chrome window is closed, kill the server
kill $SERVER_PID
