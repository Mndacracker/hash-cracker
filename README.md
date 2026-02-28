# Hash Cracker

A Python tool that cracks MD5, SHA1, SHA256 and SHA512 hashes using wordlists.

## Features
- Auto-detects hash type
- Supports MD5, SHA1, SHA256, SHA512
- Single hash or batch cracking from file
- Shows cracking speed and time taken

## Usage
```bash
# Single hash
python3 hash_cracker.py <hash> <wordlist>

# Batch cracking
python3 hash_cracker.py -f <hashfile> <wordlist>
```

## Example
```bash
python3 hash_cracker.py 5f4dcc3b5aa765d61d8327deb882cf99 wordlist.txt
# Output: CRACKED! Password: password
```

## Legal Disclaimer
For educational and authorized use only.

## Author
Massi Nori
