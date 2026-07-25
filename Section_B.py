import csv

# ==========================================================
# Section B : Practical Task
# ==========================================================

# ----------------------------------------------------------
# Task 1:
# Load the sales_data_sample.csv file and use Python
# string methods to trim whitespace and apply title
# casing to the PRODUCTLINE column.
# ----------------------------------------------------------

def load_data():

    data = []

    with open("sales_data_sample.csv", "r", encoding="latin1") as file:

        reader = csv.DictReader(file)

        for row in reader:

            product = row.get("PRODUCTLINE", "").strip()

            product = product.title()


# ----------------------------------------------------------
# Task 2:
# Iterate through the SALES column to remove
# non-numeric characters and convert the cleaned
# value into float.
# ----------------------------------------------------------

            sales = row.get("SALES", "")

            cleaned_sales = ""

            for ch in sales:
                if ch.isdigit() or ch == ".":
                    cleaned_sales += ch

            try:
                sales = float(cleaned_sales)
            except ValueError:
                continue

            data.append({
                "PRODUCTLINE": product,
                "SALES": sales
            })

    return data


# ----------------------------------------------------------
# Task 3:
# Construct a dictionary where each key is a unique
# PRODUCTLINE and the value is the cumulative sum
# of SALES.
# ----------------------------------------------------------

def build_summary(data):

    summary = {}

    for row in data:

        product = row.get("PRODUCTLINE")
        sales = row.get("SALES")

        if product in summary:
            summary[product] += sales
        else:
            summary[product] = sales

    return summary


# ----------------------------------------------------------
# Task 4:
# Use a loop and conditional logic to categorize
# product lines as "High Revenue Product" if
# total sales exceed 100000 and print the result.
# ----------------------------------------------------------

def show_result(summary):

    for product, total_sales in summary.items():

        if total_sales > 100000:
            print(product, ":", total_sales, "-> High Revenue Product")
        else:
            print(product, ":", total_sales, "-> Standard Revenue Product")


# ==========================================================
# Main Program
# ==========================================================

cleaned_data = load_data()
summary = build_summary(cleaned_data)
show_result(summary)