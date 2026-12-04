import csv
import io
import pprint

# 1. Prepare sample CSV data with some missing values
csv_data = """name,age,city
Alice,30,New York
Bob,,Los Angeles
Charlie,25,
,22,Chicago
"""

# 2. Parse the CSV data
parsed_records = []

# Use io.StringIO to treat our string data as a file object
with io.StringIO(csv_data.strip()) as file:
    # DictReader automatically maps headers as keys
    reader = csv.DictReader(file)
    
    for row in reader:
        # Convert any empty string values (missing fields) to None
        cleaned_row = {key: (value if value != '' else None) for key, value in row.items()}
        parsed_records.append(cleaned_row)

    parsed_records_comp = [{key: (value if value != '' else None) for key, value in row.items()} for row in reader]


# 3. Display the parsed list of dictionaries
import pprint
pprint.pprint(parsed_records, sort_dicts=False)  # sort_dicts=False to maintain the original order of keys