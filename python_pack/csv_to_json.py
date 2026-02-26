import csv
import json
import argparse

def convert_csv_to_json(csv_path, json_path):
    data = []
    with open(csv_path, encoding='utf-8') as csvf:
        csvReader = csv.DictReader(csvf)
        for rows in csvReader:
            data.append(rows)
            
    with open(json_path, 'w', encoding='utf-8') as jsonf:
        jsonf.write(json.dumps(data, indent=4))
    print(f"Successfully converted {csv_path} to {json_path}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Convert CSV to JSON easily.')
    parser.add_argument('csv', type=str, help='Input CSV file')
    parser.add_argument('json', type=str, help='Output JSON file')
    args = parser.parse_args()
    convert_csv_to_json(args.csv, args.json)
