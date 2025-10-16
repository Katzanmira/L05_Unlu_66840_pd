import pandas as pd  

data = pd.Series([0.25, 0.5, 0.75, 1.0])  
print("Data:\n", data)  
print("Values:", data.values)  
print("Index:", data.index)  
print("Third element:", data[2])  
print("First to third row:\n", data[:3])
