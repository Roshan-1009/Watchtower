import sys
from pathlib import Path
def show_log(path):
    total=0
    with path.open("r", encoding="utf-8") as log:
        for line in log:
            entry = line.strip()
            if not entry:
                continue
            total += 1
            print(entry)
    return total

def main():
    if len(sys.argv) == 2:
        sample = Path(sys.argv[1])
    elif len(sys.argv) > 2:
        print("Usage: practice.py [logfile]")
        return 2
    else:    
        sample=Path(__file__).with_name("sample.log")
    try:
        total = show_log(sample)
        print(f"Records: {total}")
    except Exception as e:
        print(f"Error: {e}")
        return 1
    return 0

if __name__=="__main__":
    sys.exit(main())