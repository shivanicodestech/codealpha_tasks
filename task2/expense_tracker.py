import csv
import os

filename = "expenses.csv"

amount = float(input("Enter expense amount: "))
category = input("Enter expense category: ")
note = input("Enter expense note: ")

with open(filename, "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([amount, category, note])

print("Expense saved successfully!")

total = 0

with open(filename, "r") as file:
    reader = csv.reader(file)
    for row in reader:
        total += float(row[0])

print("Total expenses:", total)