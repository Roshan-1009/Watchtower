import sys
from pathlib import Path
def show_log(path):
    total=0
    with path.open("r", encoding="utf-8") as log:
        events={}
        for line in log:
            entry = line.strip()
            field=entry.split()
            if len(field) < 2:
                continue
            events[field[1]]=events[field[1]]+1 if field[1] in events else 1
            total += 1
            print(entry)
        print(f"Total log entries: {total}")
        print(f"Unique events: {len(events)}")
        for event, count in events.items():
            print(f"{event}: {count}")
def main():
    if len(sys.argv) == 2:
        sample = Path(sys.argv[1])
    elif len(sys.argv) > 2:
        print("Usage: practice.py [logfile]")
        return 2
    else:    
        sample=Path(__file__).with_name("sample.log")
    try:
        show_log(sample)
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error: {e}")
        return 1
    return 0

if __name__=="__main__":
    sys.exit(main())