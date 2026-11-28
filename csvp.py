import csv

# Read the array of strings from a text file
with open('output_prod.txt', 'r') as file:
    strings = file.readlines()

# Clean up newlines or any extra spaces
strings = [string.strip() for string in strings]

# Write the strings into a CSV file (each string in the first column of a new row)
with open('production_ids.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    
    for string in strings:
        writer.writerow([string])  # Each string is written into a separate row
