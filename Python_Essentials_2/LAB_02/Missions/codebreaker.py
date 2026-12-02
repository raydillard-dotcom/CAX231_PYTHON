
satellite_feed = [
    "72-69-76-76-79",       #Encrypted Word 1 (ASCII decimal codes)
    "87-79-82-76-68",       #Encrypted Word 2 (ASCII decimal codes)
    42,                     #Global positioning float code (Corrupted data!)
    "  _sYstEm_oNlInE_  ",  #System status string
    "0"                     #Battery critical override multiplier
]

def decode_ascii(code_string: str) -> str:
    return "".join(chr(int(part)) for part in code_string.split("-"))

def clean_status(raw_status: str) -> str:
    return raw_status.strip().replace("_", "").lower()

def main() -> None:
    word_count = 0

    for item in satellite_feed:
        if not isinstance(item, str):
            print("[SYSTEM WARNING]: Skipped corrupted non-string data.")
            continue

        if "-" in item:
            try:
                decoded = decode_ascii(item)
                word_count += 1
                print(f"Decoded Word {word_count}: {decoded}")
            except ValueError:
                print(f"[SYSTEM WARNING]: Invalid ASCII code sequence in '{item}'.")
        elif item == "0":
            cleaned_status = clean_status(satellite_feed[3])
            print(f"Cleaned Status: {cleaned_status}")
            try:
                _ = 100 / int(item)
            except ZeroDivisionError:
                print("[SYSTEM WARNING]: Cannot divide by zero override.")

if __name__ == "__main__":
    main()