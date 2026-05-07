

import pandas as pd


def enrich_dateDuration(colA, colB, df):
    """
    Takes the two input columns and the dataframe to create a new column date_delta which is the difference, in days, between colA and colB.

    Note: ColA should be the highest of the expected date columns.
    """
    df['date_delta'] = (df[colA]-df[colB]).dt.days
    return df

if __name__ == "__main__":

    dropCount= 0

    books  = pd.read_csv("Books.csv")
    customers  = pd.read_csv("Customers.csv")



    #print(customers.head())
    #print(customers.describe())

    books = books.dropna()
    #print(books.head())
    #print(books.describe())

    customers = customers.dropna()


    books.drop(16, inplace=True)

    books = books.dropna()

    # Converting the date of purchase to date format
    try: 
        books['Book checkout'] = books['Book checkout'].str.replace('"', "", regex=True)
        books['Book checkout'] = pd.to_datetime(books['Book checkout'], format='mixed' ) 
        books.head()
    except Exception as e:
        print(f"Error Occured: {e}")

     


    #enrich_dateDuration(df=books, colA='Book checkout', colB='Book Return')
 
    print(customers)    
    print(books) 




