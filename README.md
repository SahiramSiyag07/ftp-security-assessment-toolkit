# FTP Cracker - Python Brute Force Tool

> **⚠️ DISCLAIMER**: This tool is for **educational and ethical hacking purposes only**. Unauthorized access to computer systems without explicit permission is **illegal** and punishable under cybersecurity laws. Always obtain proper authorization before testing.

## 📋 Project Overview

This project consists of two Python scripts for FTP security testing:

1. **ftp_brute.py** - Basic FTP brute-force script
2. **advanced_ftp_brute.py** - Advanced version with multi-threading and additional features

## 🎯 Key Concepts Covered

- FTP authentication mechanisms and security vulnerabilities
- Brute-force and dictionary attack methodologies
- Python libraries: `ftplib`, `argparse`, `threading`, `queue`
- Network timeout and error handling
- Multi-threading for performance optimization
- Retry mechanisms with exponential backoff

## 📁 Files

| File | Description |
|------|-------------|
| `ftp_brute.py` | Basic FTP cracker with single username support |
| `advanced_ftp_brute.py` | Advanced FTP cracker with multi-threading |
| `passwords.txt` | Sample password list for testing |
| `README.md` | This documentation file |

## 🚀 Usage

### Basic FTP Cracker (ftp_brute.py)

#### Features:
- Single username testing
- Password list support
- Sequential testing (single-threaded)
- Retry mechanism with configurable delays
- Automatic credential saving

#### Syntax:
```bash
python ftp_brute.py -t <target> -u <username> -p <password_file> [options]
```

#### Options:
| Option | Description | Default |
|--------|-------------|---------|
| `-t, --target` | Target FTP server (required) | - |
| `-u, --username` | Username to test (required) | - |
| `-p, --passwords` | Password list file (required) | - |
| `-r, --retries` | Max retry attempts | 3 |
| `-d, --delay` | Delay between retries (seconds) | 5 |
| `--timeout` | Connection timeout (seconds) | 10 |

#### Examples:
```bash
# Basic usage
python ftp_brute.py -t 192.168.1.100 -u admin -p passwords.txt

# With custom retry settings
python ftp_brute.py -t ftp.example.com -u root -p passwords.txt -r 5 -d 3

# With longer timeout
python ftp_brute.py -t 192.168.1.100 -u admin -p passwords.txt --timeout 15
```

---

### Advanced FTP Cracker (advanced_ftp_brute.py)

#### Features:
- Username list support
- Password list support
- Dynamic password generation
- Multi-threading for faster attacks
- Exponential backoff retry mechanism
- Progress tracking with statistics
- Thread-safe credential logging

#### Syntax:
```bash
python advanced_ftp_brute.py -t <target> (-u <username> | -U <userlist>) [options]
```

#### Options:
| Option | Description | Default |
|--------|-------------|---------|
| `-t, --target` | Target FTP server (required) | - |
| `-u, --username` | Single username | - |
| `-U, --userlist` | Username list file | - |
| `-p, --passlist` | Password list file | - |
| `--gen-length` | Generated password length | 8 |
| `--gen-count` | Number of passwords to generate | 0 |
| `--gen-lower` | Use lowercase in generation | True |
| `--gen-upper` | Use uppercase in generation | True |
| `--gen-digits` | Use digits in generation | True |
| `--gen-special` | Use special chars in generation | False |
| `--threads` | Number of threads | 5 |
| `--retries` | Max retry attempts | 3 |
| `--delay` | Initial retry delay (seconds) | 5 |
| `--timeout` | Connection timeout (seconds) | 10 |
| `--continue` | Continue after finding credentials | False |

#### Examples:

```bash
# Single username with password list
python advanced_ftp_brute.py -t 192.168.1.100 -u admin -p passwords.txt

# Username list with password list, 10 threads
python advanced_ftp_brute.py -t ftp.example.com -U users.txt -p passwords.txt --threads 10

# Generate passwords dynamically
python advanced_ftp_brute.py -t 192.168.1.100 -u admin --gen-length 6 --gen-count 10000

# Full options with 20 threads
python advanced_ftp_brute.py -t target.com -U users.txt -p passwords.txt \
    --threads 20 --retries 5 --delay 2 --timeout 15

# Continue testing even after finding valid credentials
python advanced_ftp_brute.py -t 192.168.1.100 -u admin -p passwords.txt --continue
```

## 📊 Output

### Console Output:
- Real-time progress with attempt count
- Success/failure messages for each attempt
- Thread identification (advanced version)
- Statistics summary at completion

### Saved Results:
Successful credentials are automatically saved to `successful_logins.txt`:
```
[2025-01-15 10:30:45] 192.168.1.100 | admin:password123
```

## 🔧 Setting Up a Test Environment

To practice safely, set up a local FTP server:

### Using Python (pyftpdlib):
```bash
# Install
pip install pyftpdlib

# Run anonymous FTP server
python -m pyftpdlib -p 2121 -w

# Or with authentication
python -m pyftpdlib -p 2121 -u admin -P test123
```

### Using Docker:
```bash
docker run -d -p 21:21 -p 21000-21010:21000-21010 \
  -e USERS="admin|test123" \
  delfer/alpine-ftp-server
```

## 📈 Performance Tips

1. **Thread Count**: Start with 5-10 threads and adjust based on server response
2. **Retry Settings**: Increase retries for unstable connections
3. **Timeout**: Adjust based on network latency
4. **Wordlists**: Use targeted wordlists for better results
5. **Rate Limiting**: Be aware that some servers implement rate limiting

## 🛡️ Countermeasures & Defense

Understanding these attacks helps in defending against them:

1. **Strong Passwords**: Enforce complex password policies
2. **Account Lockout**: Implement account lockout after failed attempts
3. **Rate Limiting**: Limit connection attempts per IP
4. **IP Blocking**: Block IPs with suspicious activity
5. **Two-Factor Authentication**: Add 2FA for FTP access
6. **FTP over TLS**: Use FTPS or SFTP instead of plain FTP
7. **Monitoring**: Log and monitor FTP access attempts
8. **Network Segmentation**: Isolate FTP servers in secure network zones

## 🔮 Future Enhancements

Possible improvements for students to implement:

- [ ] **Proxy Support**: Implement proxy rotation to bypass IP blocking
- [ ] **GUI Interface**: Create a graphical user interface using Tkinter or PyQt
- [ ] **Machine Learning**: Train models to predict common passwords
- [ ] **Anonymous Login Testing**: Detect misconfigured anonymous access
- [ ] **Enhanced Reporting**: Generate HTML/PDF reports
- [ ] **Distributed Attacks**: Coordinate attacks across multiple machines
- [ ] **Protocol Support**: Add SFTP and FTPS support
- [ ] **Credential Stuffing**: Test leaked credentials from databases

## 📚 Learning Resources

- [Python ftplib Documentation](https://docs.python.org/3/library/ftplib.html)
- [OWASP Brute Force Attack](https://owasp.org/www-community/attacks/Brute_force_attack)
- [NIST Password Guidelines](https://pages.nist.gov/800-63-3/sp800-63b.html)

## ⚖️ Legal Notice

This tool is intended for:
- Educational purposes
- Authorized penetration testing
- Security research with permission
- Defensive security testing

**Unauthorized use is strictly prohibited**. The authors assume no liability for misuse of this tool.

## 🤝 Contributing

Students are encouraged to:
1. Implement additional features
2. Optimize performance
3. Add new attack vectors
4. Improve error handling
5. Create comprehensive tests

## 🧪 Testing Results

Both scripts have been thoroughly tested against a local FTP test server.

### Test Environment
- **FTP Server**: pyftpdlib test server on 127.0.0.1:2121
- **Test Credentials**: 
  - admin / test123
  - user / password123
  - ftpuser / ftp123

### Test 1: Basic FTP Cracker (ftp_brute.py)
```bash
python ftp_brute.py -t 127.0.0.1 --port 2121 -u admin -p passwords.txt --timeout 5 -r 2 -d 2
```

**Results:**
- ✅ Successfully connected to FTP server on custom port
- ✅ Tested 47/66 passwords before finding match
- ✅ Correctly identified valid credentials: admin:test123
- ✅ Saved results to successful_logins.txt
- ✅ Retry mechanism worked correctly
- ✅ Progress tracking accurate

### Test 2: Advanced FTP Cracker (advanced_ftp_brute.py)
```bash
python advanced_ftp_brute.py -t 127.0.0.1 --port 2121 -u user -p passwords.txt --threads 3 --timeout 5 --retries 2 --delay 2
```

**Results:**
- ✅ Multi-threading worked (3 concurrent threads)
- ✅ Successfully found credentials: user:password123
- ✅ Thread-safe credential logging
- ✅ Progress tracking with rate calculation
- ✅ Exponential backoff retry mechanism
- ✅ Server banner capture working
- ✅ File listing capability confirmed

### Test Output Sample
```
[+] SUCCESS! Valid credentials found:
    Host: 127.0.0.1
    Username: admin
    Password: test123
    Accessible files: 2 items

[+] Credentials saved to successful_logins.txt
```

## 📝 License

This project is for educational use only. See DISCLAIMER in each script file.

---

**Created for Cybersecurity Education | Use Responsibly**
