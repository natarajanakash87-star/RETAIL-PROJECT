import sys
import csv

reader = csv.reader(sys.stdin)

next(reader, None)

for row in reader:
    if len(row) == 8:
        product = row[2]
        total_sales = row[6]

        print(f"{product}\t{total_sales}")