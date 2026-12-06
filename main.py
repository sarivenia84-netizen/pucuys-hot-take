ENTRY_LINE = "The most dangerous code in your repo was written in thirty seconds, merged on green tests, and will outlive everyone who understood it."

def write_entry():
    import os
    os.makedirs("/output", exist_ok=True)
    line = ENTRY_LINE.strip()
    assert len(line) <= 200, f"Entry line too long: {len(line)} chars"
    with open("/output/entry.txt", "w") as f:
        f.write(line)
    result = f"{line} (length: {len(line)})"
    print(result)

if __name__ == "__main__":
    write_entry()