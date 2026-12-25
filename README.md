PROJECT TITLE:
Educational Keylogger with Encrypted Log Storage

--------------------------------------------

PROJECT PURPOSE:
This project is developed as part of an internship assignment to
understand how keyloggers work from a cybersecurity perspective.

The goal is to study:
- How keyboard input can be captured
- Why keyloggers are dangerous if misused
- How sensitive data must be protected using encryption
- How such threats are detected and prevented by security solutions

This project is strictly for EDUCATIONAL and ETHICAL use only.

--------------------------------------------

ETHICAL & LEGAL NOTICE:
This keylogger is designed ONLY for:
- Educational learning
- Cybersecurity research
- Authorized testing on systems owned by the user

Running keylogging software on systems without explicit consent
is illegal and unethical.

The author does NOT support or promote malicious usage.

--------------------------------------------

FILES IN THIS PROJECT:

1. keylogger.py
   - Captures keyboard input
   - Encrypts keystrokes using AES (Fernet)
   - Stores logs in encrypted format

2. decrypt_logs.py
   - Decrypts the encrypted log file
   - Used only for authorized access and demonstration

3. secret.key
   - Symmetric encryption key
   - Generated automatically on first run
   - Must be kept secure

4. encrypted_logs.enc
   - Encrypted keystroke log file
   - Cannot be read without the secret key

--------------------------------------------

HOW TO RUN THE PROJECT:

1. Ensure Python is installed
2. Install required libraries:
   pip install pynput cryptography

3. Run the keylogger:
   python keylogger.py

4. Type some text
5. Press ESC to stop logging

--------------------------------------------

HOW TO READ THE LOGS:

1. Run the decryption script:
   python decrypt_logs.py

2. Decrypted keystrokes will be displayed on the screen

--------------------------------------------

SECURITY NOTE:
Keystroke logs are stored in encrypted form to ensure confidentiality.
Even if the log file is accessed, the contents remain protected
without the encryption key.

--------------------------------------------

DISCLAIMER:
This project is created only to understand cybersecurity threats
and defensive mechanisms. Any misuse of this code is solely the
responsibility of the user.

--------------------------------------------

END OF README
