
import pandas as pd
dropCount= 0


books  = pd.read_csv("Books.csv")
customers  = pd.read_csv("Customers.csv")


print(customers.head())
print(customers.describe())

books = books.dropna()
print(books.head())
print(books.describe())





