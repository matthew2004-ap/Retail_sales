import pandas as pd

data = pd.read_csv("retail_sales.csv")
print(data)

#Remove duplicate rows
data = data.drop_duplicates()
print(data)

# Date column to datetime format
data['Date'] = pd.to_datetime(data['Date'])
print(data)