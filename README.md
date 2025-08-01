# Fortigate Port Manager

A Python-based solution for automatically rebooting (disabling and re-enabling) Fortigate firewall ports using REST API. The application runs in a Docker container with cron scheduling to execute at 3:00 AM daily.

## Features

- **Automated Port Management**: Disable and re-enable specified Fortigate ports via REST API
- **Configurable Wait Time**: Customizable delay between disable and enable operations
- **Docker Containerized**: Easy deployment and management
- **Cron Scheduling**: Automatic execution at 3:00 AM daily
- **Comprehensive Logging**: Detailed logs for monitoring and troubleshooting
- **Environment Configuration**: Secure configuration via environment variables
- **SSL Flexibility**: Option to verify or skip SSL certificate validation

## Quick Start

### Prerequisites

- Docker and Docker Compose installed
- Access to a Fortigate firewall with REST API enabled
- Admin credentials for the Fortigate device

### Setup Instructions

1. **Clone or download this project**

2. **Configure environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your Fortigate details
   ```

3. **Edit the .env file** with your Fortigate configuration:
   ```env
   FORTIGATE_HOST=192.168.1.1
   FORTIGATE_PASSWORD=your_admin_password
   FORTIGATE_USER=admin
   PORT_NAME=wan2
   WAIT_TIME=60
   VERIFY_SSL=false
   ```

4. **Build and start the container**:
   ```bash
   docker-compose up -d
   ```

5. **Verify the container is running**:
   ```bash
   docker-compose logs -f
   ```

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `FORTIGATE_HOST` | Yes | - | IP address or hostname of Fortigate device |
| `FORTIGATE_PASSWORD` | Yes | - | Admin password for Fortigate |
| `FORTIGATE_USER` | No | `admin` | Username for Fortigate authentication |
| `PORT_NAME` | No | `wan2` | Name of the port to manage |
| `WAIT_TIME` | No | `60` | Seconds to wait between disable and enable |
| `VERIFY_SSL` | No | `false` | Whether to verify SSL certificates |

## Usage

### Automatic Execution
The container automatically runs the port reboot at 3:00 AM daily via cron.

### Manual Execution
To manually trigger a port reboot:

```bash
# Run inside the container
docker-compose exec fortigate-reboot python fortigate_port_manager.py

# Or run as a one-off container
docker-compose run --rm fortigate-reboot python fortigate_port_manager.py
```

### Standalone Python Script
You can also run the script directly without Docker:

```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables
export FORTIGATE_HOST=192.168.1.1
export FORTIGATE_PASSWORD=your_password
export PORT_NAME=wan2

# Run the script
python fortigate_port_manager.py
```

## Monitoring and Logs

### View Container Logs
```bash
# Follow live logs
docker-compose logs -f

# View recent logs
docker-compose logs --tail=50
```

### View Cron Logs
```bash
# Access container shell
docker-compose exec fortigate-reboot bash

# View cron logs
tail -f /var/log/cron.log
```

### Application Logs
The Python script creates its own log file (`fortigate_port_manager.log`) with detailed execution information.

## Customization

### Change Schedule
To modify the cron schedule, edit the `crontab` file before building:

```cron
# Run at 2:30 AM instead of 3:00 AM
30 2 * * * root cd /app && /usr/local/bin/python fortigate_port_manager.py >> /var/log/cron.log 2>&1
```

### Multiple Ports
To manage multiple ports, you can:
1. Create multiple containers with different configurations
2. Modify the script to handle multiple ports
3. Run multiple instances with different `PORT_NAME` values

## Troubleshooting

### Common Issues

1. **Authentication Failed**
   - Verify `FORTIGATE_HOST`, `FORTIGATE_USER`, and `FORTIGATE_PASSWORD`
   - Ensure REST API is enabled on Fortigate
   - Check if admin user has sufficient privileges

2. **SSL Certificate Errors**
   - Set `VERIFY_SSL=false` for self-signed certificates
   - Or add proper CA certificates to the container

3. **Port Not Found**
   - Verify the `PORT_NAME` exists on your Fortigate device
   - Check the exact interface name in Fortigate configuration

4. **Container Won't Start**
   - Check Docker logs: `docker-compose logs`
   - Verify all required environment variables are set

### Testing Connection
```bash
# Test if you can reach the Fortigate API
curl -k -u admin:password https://YOUR_FORTIGATE_IP/api/v2/cmdb/system/interface/wan2
```

## Security Considerations

- Store sensitive credentials securely (use Docker secrets in production)
- Use strong passwords for Fortigate admin accounts
- Limit network access to the Fortigate management interface
- Consider using API keys instead of admin passwords if supported
- Regularly rotate credentials

## Docker Commands Reference

```bash
# Build the image
docker-compose build

# Start in background
docker-compose up -d

# Stop the container
docker-compose down

# View logs
docker-compose logs -f

# Access container shell
docker-compose exec fortigate-reboot bash

# Rebuild and restart
docker-compose down && docker-compose up -d --build
```

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this tool.

## License

This project is provided as-is for educational and operational purposes.
