import csv

with open('sample_data.csv', mode='r') as infile:
    reader = csv.DictReader(infile)
    selected_columns = ['Name', 'Email']

    with open('summary.csv', mode='w', newline='') as outfile:
        writer = csv.DictWriter(outfile, fieldnames=selected_columns)
        writer.writeheader()
        for row in reader:
            filtered_row = {key: row[key] for key in selected_columns}
            writer.writerow(filtered_row)

print("Summary CSV created successfully.")
