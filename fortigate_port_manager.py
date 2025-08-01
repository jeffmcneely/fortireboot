#!/usr/bin/env python3
"""
Fortigate Port Manager
Disables and re-enables a specified port on a Fortigate firewall using REST API.
"""

import os
import sys
import time
import logging
import requests
from datetime import datetime
from typing import Optional

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('fortigate_port_manager.log')
    ]
)
logger = logging.getLogger(__name__)


class FortigatePortManager:
    """Manages Fortigate firewall port operations via REST API."""
    
    def __init__(self, host: str, username: str, password: str, port_name: str, verify_ssl: bool = False):
        """
        Initialize the Fortigate Port Manager.
        
        Args:
            host: Fortigate IP address or hostname
            username: Fortigate admin username
            password: Fortigate admin password
            port_name: Name of the port to manage (e.g., 'wan2')
            verify_ssl: Whether to verify SSL certificates
        """
        self.host = host
        self.username = username
        self.password = password
        self.port_name = port_name
        self.verify_ssl = verify_ssl
        self.base_url = f"https://{host}/api/v2"
        self.session = requests.Session()
        self.session.verify = verify_ssl
        
        # Disable SSL warnings if not verifying certificates
        if not verify_ssl:
            import urllib3
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    
    def authenticate(self) -> bool:
        """
        Authenticate with the Fortigate device.
        
        Returns:
            bool: True if authentication successful, False otherwise
        """
        try:
            auth_url = f"{self.base_url}/cmdb/system/admin"
            response = self.session.get(
                auth_url,
                auth=(self.username, self.password),
                timeout=30
            )
            
            if response.status_code == 200:
                logger.info("Successfully authenticated with Fortigate")
                return True
            else:
                logger.error(f"Authentication failed: {response.status_code}")
                return False
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Authentication error: {e}")
            return False
    
    def get_interface_status(self) -> Optional[dict]:
        """
        Get the current status of the specified interface.
        
        Returns:
            dict: Interface configuration or None if error
        """
        try:
            url = f"{self.base_url}/cmdb/system/interface/{self.port_name}"
            response = self.session.get(url, timeout=30)
            
            if response.status_code == 200:
                data = response.json()
                logger.info(f"Retrieved status for interface {self.port_name}")
                return data
            else:
                logger.error(f"Failed to get interface status: {response.status_code}")
                return None
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Error getting interface status: {e}")
            return None
    
    def set_interface_status(self, status: str) -> bool:
        """
        Set the interface status (up or down).
        
        Args:
            status: 'up' to enable, 'down' to disable
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            url = f"{self.base_url}/cmdb/system/interface/{self.port_name}"
            data = {
                "status": status
            }
            
            response = self.session.put(url, json=data, timeout=30)
            
            if response.status_code == 200:
                logger.info(f"Successfully set interface {self.port_name} to {status}")
                return True
            else:
                logger.error(f"Failed to set interface status: {response.status_code}")
                logger.error(f"Response: {response.text}")
                return False
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Error setting interface status: {e}")
            return False
    
    def disable_port(self) -> bool:
        """Disable the specified port."""
        logger.info(f"Disabling port {self.port_name}")
        return self.set_interface_status("down")
    
    def enable_port(self) -> bool:
        """Enable the specified port."""
        logger.info(f"Enabling port {self.port_name}")
        return self.set_interface_status("up")
    
    def reboot_port(self, wait_seconds: int = 60) -> bool:
        """
        Disable port, wait, then re-enable it.
        
        Args:
            wait_seconds: Number of seconds to wait between disable and enable
            
        Returns:
            bool: True if both operations successful, False otherwise
        """
        logger.info(f"Starting port reboot sequence for {self.port_name}")
        
        # Disable port
        if not self.disable_port():
            logger.error("Failed to disable port")
            return False
        
        # Wait
        logger.info(f"Waiting {wait_seconds} seconds...")
        time.sleep(wait_seconds)
        
        # Re-enable port
        if not self.enable_port():
            logger.error("Failed to re-enable port")
            return False
        
        logger.info("Port reboot sequence completed successfully")
        return True


def main():
    """Main function to execute the port reboot."""
    # Get configuration from environment variables
    fortigate_host = os.getenv('FORTIGATE_HOST')
    fortigate_user = os.getenv('FORTIGATE_USER', 'admin')
    fortigate_password = os.getenv('FORTIGATE_PASSWORD')
    port_name = os.getenv('PORT_NAME', 'wan2')
    wait_time = int(os.getenv('WAIT_TIME', '60'))
    verify_ssl = os.getenv('VERIFY_SSL', 'false').lower() == 'true'
    
    # Validate required environment variables
    if not fortigate_host:
        logger.error("FORTIGATE_HOST environment variable is required")
        sys.exit(1)
    
    if not fortigate_password:
        logger.error("FORTIGATE_PASSWORD environment variable is required")
        sys.exit(1)
    
    logger.info(f"Starting Fortigate port manager for {port_name} on {fortigate_host}")
    logger.info(f"Execution time: {datetime.now()}")
    
    # Initialize port manager
    manager = FortigatePortManager(
        host=fortigate_host,
        username=fortigate_user,
        password=fortigate_password,
        port_name=port_name,
        verify_ssl=verify_ssl
    )
    
    # Authenticate
    if not manager.authenticate():
        logger.error("Failed to authenticate with Fortigate")
        sys.exit(1)
    
    # Execute port reboot
    success = manager.reboot_port(wait_time)
    
    if success:
        logger.info("Port reboot completed successfully")
        sys.exit(0)
    else:
        logger.error("Port reboot failed")
        sys.exit(1)


if __name__ == "__main__":
    main()
