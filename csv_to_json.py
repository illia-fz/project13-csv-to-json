import csv, json
def csv_to_json(csv_file, json_file):
        """
    Convert a CSV file to JSON.

    Parameters:
        csv_file (str): Path to the input CSV file.
        json_file (str): Path to the output JSON file.

    Returns:
        None
    """
    with open(csv_file, newline='') as f:
        reader = csv.DictReader(f)
        data = list(reader)
    with open(json_file, 'w') as f:
        json.dump(data, f, indent=2)
if __name__ == '__main__':
    csv_path = input('Enter CSV file path: ')
    json_path = input('Enter output JSON file path: ')
    try:
        csv_to_json(csv_path, json_path)
        print('Converted successfully.')
    except Exception as e:
        print('Error:', e)
