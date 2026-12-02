# Stockholm

A 42 Cybersecurity Piscine project studying ransomware, authenticated encryption,
and file recovery in an isolated educational environment.

## Requirements

- Docker and Make
- Python 3
- `cryptography` (Fernet)

## Command-line interface

| Option | Description |
| --- | --- |
| `-h`, `--help` | Display the help message. |
| `-v`, `--version` | Display the program version. |
| `-r`, `--reverse KEY` | Recovery mode. |
| `-s`, `--silent` | Suppress normal output. |

## Usage

- Run make to build and start the Docker container.
- Run make test-samples in a second terminal to load the sample files into /home/student/infection.
- The Stockholm executable is located in /app.
- Run executable.
- Files are now encrypted
- The -r KEY option is used for file recovery.
- Run executable with -r and the key that is located in /home/student to reverse the encryption.

Only use disposable test files inside the isolated Docker container.

## Cryptography

Fernet provides authenticated symmetric encryption using AES-128-CBC and
HMAC-SHA256. Its generated keys contain 32 random bytes encoded in URL-safe Base64.
Authentication detects modified ciphertext and incorrect keys during recovery.

## Laboratory safety

- Use an isolated, non-root Linux container with networking disabled.
- Never mount host directories or use personal files.
- Use only disposable synthetic samples and preserve untouched originals.
- Demonstrate encryption and recovery on independent sample copies.
- Verify recovered data against the original samples.

For educational use only.
