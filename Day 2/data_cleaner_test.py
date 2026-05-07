import pandas as pd
import unittest
from DataCleaning import enrich_dateDuration 


data = [['2026-01-01', '2026-01-10'], ['2026-02-01', '2026-02-10'] , ['2026-03-01', '2026-03-10']]

data = pd.DataFrame(data, columns = ['Checkout','Return'] )
data['Checkout'] = pd.to_datetime(data['Checkout'], format='mixed' ) 
data['Return'] = pd.to_datetime(data['Return'], format='mixed' ) 


print(data.head())

enrich_dateDuration(colA = 'Checkout', colB= 'Return',df=data)

print(data.head())

