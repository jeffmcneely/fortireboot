# Copilot Instructions

<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

This is a Python project for managing Fortigate firewall ports via REST API. The project includes:

- A Python script that disables and re-enables a specified port (wan2) using Fortigate REST API
- Docker containerization for deployment
- Cron job scheduling to run the script at 3 AM daily
- Environment variable configuration for Fortigate IP and port settings

When writing code for this project:
- Use proper error handling for REST API calls
- Follow security best practices for API authentication
- Use environment variables for configuration
- Include appropriate logging for troubleshooting
- Follow Docker best practices for containerization
