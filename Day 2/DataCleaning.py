
import pandas as pd

books  = pd.read_csv("Books.csv")
customers  = pd.read_csv("Customers.csv")
customers = customers.dropna()
print(customers.head())
books = books.dropna()
books['Book checkout'] = books['Book checkout'].str.replace('"','')
print(books.head())


customers.to_csv('customers_clean.csv')
print("customers exported")

books.to_csv('books_clean.csv')
print("books exported")





