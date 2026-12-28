import sys

current_product = None
total = 0

for line in sys.stdin:
    line = line.strip()

    if not line:
        continue

    product, sales = line.split("\t")
    sales = int(sales)

    if current_product == product:
        total += sales
    else:
        if current_product is not None:
            print(f"{current_product}\t{total}")

        current_product = product
        total = sales

if current_product is not None:
    print(f"{current_product}\t{total}")