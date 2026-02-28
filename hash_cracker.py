import hashlib
import sys
import time
from datetime import datetime

def detect_hash_type(hash_str):
    length = len(hash_str)
    if length == 32:
        return "md5"
    elif length == 40:
        return "sha1"
    elif length == 64:
        return "sha256"
    elif length == 128:
        return "sha512"
    else:
        return "unknown"

def hash_word(word, hash_type):
    word_bytes = word.encode("utf-8")
    if hash_type == "md5":
        return hashlib.md5(word_bytes).hexdigest()
    elif hash_type == "sha1":
        return hashlib.sha1(word_bytes).hexdigest()
    elif hash_type == "sha256":
        return hashlib.sha256(word_bytes).hexdigest()
    elif hash_type == "sha512":
        return hashlib.sha512(word_bytes).hexdigest()
    return None

def crack_hash(target_hash, wordlist_path):
    target_hash = target_hash.strip().lower()
    hash_type = detect_hash_type(target_hash)
    print("=" * 55)
    print("  Hash Cracker - by Massi Nori")
    print("=" * 55)
    print(f"  Target Hash : {target_hash}")
    print(f"  Hash Type   : {hash_type.upper()}")
    print(f"  Wordlist    : {wordlist_path}")
    print(f"  Started     : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 55)
    if hash_type == "unknown":
        print("[!] Could not detect hash type.")
        return
    try:
        with open(wordlist_path, "r", errors="ignore") as f:
            words = f.readlines()
    except FileNotFoundError:
        print(f"[!] Wordlist not found: {wordlist_path}")
        return
    start_time = time.time()
    count = 0
    print(f"[*] Cracking... ({len(words):,} words to try)")
    for word in words:
        word = word.strip()
        if not word:
            continue
        count += 1
        hashed = hash_word(word, hash_type)
        if hashed == target_hash:
            elapsed = time.time() - start_time
            print(f"  [+] CRACKED!")
            print(f"  [+] Password : {word}")
            print(f"  [+] Attempts : {count:,}")
            print(f"  [+] Time     : {elapsed:.2f} seconds")
            return word
    elapsed = time.time() - start_time
    print(f"  [-] Not cracked after {count:,} attempts ({elapsed:.2f}s)")
    return None

def crack_file(hash_file, wordlist_path):
    try:
        with open(hash_file, "r") as f:
            hashes = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"[!] Hash file not found: {hash_file}")
        return
    cracked = 0
    for h in hashes:
        result = crack_hash(h, wordlist_path)
        if result:
            cracked += 1
    print(f"[*] Batch complete: {cracked}/{len(hashes)} hashes cracked")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage:")
        print("  python3 hash_cracker.py <hash> <wordlist>")
        print("  python3 hash_cracker.py -f <hashfile> <wordlist>")
        sys.exit(1)
    if sys.argv[1] == "-f":
        crack_file(sys.argv[2], sys.argv[3])
    else:
        crack_hash(sys.argv[1], sys.argv[2])
