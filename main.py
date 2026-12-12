import argparse
from csv_organizer import (read_records, write_records, search_records,
                           filter_records, calculate_stats, add_record, remove_record)

def show(records):
    if not records:
        print("No records found.")
    for r in records:
        print(f'{r["id"]}: {r["name"]} | age {r["age"]} | grade {r["grade"]}')

def main():
    p = argparse.ArgumentParser(description="Manage student records in CSV files")
    s = p.add_subparsers(dest="command", required=True)
    for command in ("show", "stats"):
        sub = s.add_parser(command)
        sub.add_argument("file")
    sub = s.add_parser("search"); sub.add_argument("file"); sub.add_argument("--name", required=True)
    sub = s.add_parser("filter"); sub.add_argument("file"); sub.add_argument("--min-grade", type=float, required=True)
    sub = s.add_parser("add"); sub.add_argument("file"); sub.add_argument("--name", required=True); sub.add_argument("--age", type=int, required=True); sub.add_argument("--grade", type=float, required=True)
    sub = s.add_parser("remove"); sub.add_argument("file"); sub.add_argument("--id", type=int, required=True)
    sub = s.add_parser("export"); sub.add_argument("file"); sub.add_argument("--output", required=True)
    args = p.parse_args()
    try:
        records = read_records(args.file)
        if args.command == "show": show(records)
        elif args.command == "search": show(search_records(records, args.name))
        elif args.command == "filter": show(filter_records(records, args.min_grade))
        elif args.command == "stats":
            x = calculate_stats(records)
            print(f'Count: {x["count"]}\nAverage grade: {x["average"]:.2f}\nHighest: {x["highest"]}\nLowest: {x["lowest"]}')
        elif args.command == "add":
            write_records(args.file, add_record(records, args.name, args.age, args.grade))
            print("Record added.")
        elif args.command == "remove":
            write_records(args.file, remove_record(records, args.id)); print("Record removed.")
        elif args.command == "export":
            write_records(args.output, records); print(f"Exported {len(records)} records.")
    except (OSError, ValueError) as e:
        p.exit(1, f"Error: {e}\n")

if __name__ == "__main__":
    main()
