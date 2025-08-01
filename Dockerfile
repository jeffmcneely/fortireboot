FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    cron \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the Python script
COPY fortigate_port_manager.py .

# Make the script executable
RUN chmod +x fortigate_port_manager.py

# Copy the cron job file
COPY crontab /etc/cron.d/fortigate-reboot

# Give execution rights on the cron job
RUN chmod 0644 /etc/cron.d/fortigate-reboot

# Apply cron job
RUN crontab /etc/cron.d/fortigate-reboot

# Create the log file to be able to run tail
RUN touch /var/log/cron.log

# Copy entrypoint script
COPY entrypoint.sh .
RUN chmod +x entrypoint.sh

# Run the entrypoint script
ENTRYPOINT ["./entrypoint.sh"]
