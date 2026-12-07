import os
import sys

FRIDAY_LIE = "We tested it on staging, which is exactly like production except for the traffic, the data, the config, and the load."

def validate_lie(text):
    cleaned = text.strip()
    if not cleaned or len(cleaned) > 140:
        return None
    return cleaned

def resolve_destination():
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"

def write_entry(destination, text):
    """Write the one-line entry, falling back to the working directory."""
    try:
        with open(destination, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")

def main():
    cleaned = validate_lie(FRIDAY_LIE)
    if cleaned is None:
        sys.exit(1)
    destination = resolve_destination()
    write_entry(destination, cleaned)

if __name__ == "__main__":
    main()
