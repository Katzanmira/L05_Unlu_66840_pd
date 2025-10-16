import pandas as pd

letters = ['U', 'N', 'L', 'U']
data = pd.Series([0.25, 0.5, 0.75, 1.0], index=letters)  
print("Data:\n", data)  
print("Values:", data.values)  
print("Index:", data.index)  
