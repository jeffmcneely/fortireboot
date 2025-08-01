#!/bin/bash

# Create log directory if it doesn't exist
mkdir -p /var/log

# Start cron service
service cron start

# Print environment variables for debugging (without showing passwords)
echo "Container started at $(date)"
echo "FORTIGATE_HOST: ${FORTIGATE_HOST:-'Not set'}"
echo "FORTIGATE_USER: ${FORTIGATE_USER:-'admin'}"
echo "PORT_NAME: ${PORT_NAME:-'wan2'}"
echo "WAIT_TIME: ${WAIT_TIME:-'60'}"
echo "VERIFY_SSL: ${VERIFY_SSL:-'false'}"

# Verify that required environment variables are set
if [ -z "$FORTIGATE_HOST" ]; then
    echo "ERROR: FORTIGATE_HOST environment variable is required"
    exit 1
fi

if [ -z "$FORTIGATE_PASSWORD" ]; then
    echo "ERROR: FORTIGATE_PASSWORD environment variable is required"
    exit 1
fi

echo "Cron job scheduled to run at 3:00 AM daily"
echo "You can run the script manually with: python fortigate_port_manager.py"

# Keep the container running and show cron logs
tail -f /var/log/cron.log
