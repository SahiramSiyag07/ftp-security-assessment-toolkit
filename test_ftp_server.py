#!/usr/bin/env python3
"""
Test FTP Server for FTP Cracker Testing
========================================

This script creates a simple FTP server for testing the FTP cracker tools.
It includes predefined credentials for testing purposes.

Test Credentials:
- Username: admin, Password: test123
- Username: user, Password: password123
- Username: ftpuser, Password: ftp123
"""

from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler
from pyftpdlib.servers import FTPServer
import os
import sys


def create_test_directory():
    """Create a test directory for FTP server."""
    test_dir = "ftp_test_dir"
    if not os.path.exists(test_dir):
        os.makedirs(test_dir)
        # Create some test files
        with open(os.path.join(test_dir, "welcome.txt"), "w") as f:
            f.write("Welcome to the test FTP server!\n")
        with open(os.path.join(test_dir, "readme.txt"), "w") as f:
            f.write("This is a test server for FTP cracker testing.\n")
    return os.path.abspath(test_dir)


def main():
    """Start the test FTP server."""
    # Create test directory
    ftp_dir = create_test_directory()
    print(f"[+] FTP root directory: {ftp_dir}")
    
    # Create authorizer and add users
    authorizer = DummyAuthorizer()
    
    # Add test users (these are the credentials to crack)
    authorizer.add_user("admin", "test123", ftp_dir, perm="elradfmw")
    authorizer.add_user("user", "password123", ftp_dir, perm="elradfmw")
    authorizer.add_user("ftpuser", "ftp123", ftp_dir, perm="elradfmw")
    
    # Add anonymous user (optional)
    authorizer.add_anonymous(ftp_dir, perm="elr")
    
    # Create FTP handler
    handler = FTPHandler
    handler.authorizer = authorizer
    handler.banner = "Welcome to Test FTP Server - For Educational Use Only"
    
    # Create FTP server
    server = FTPServer(("127.0.0.1", 2121), handler)
    server.max_cons = 256
    server.max_cons_per_ip = 5
    
    print("\n" + "="*60)
    print("Test FTP Server Started")
    print("="*60)
    print("Server: 127.0.0.1:2121")
    print("\nTest Credentials:")
    print("  admin / test123")
    print("  user / password123")
    print("  ftpuser / ftp123")
    print("  anonymous / (no password)")
    print("\nPress Ctrl+C to stop the server")
    print("="*60 + "\n")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[!] Server stopped by user")
        sys.exit(0)


if __name__ == "__main__":
    main()
