import pandas as pd
import numpy as np  

data = pd.Series([10, 20, 30, 40], index=['a', 'b', 'c', 'd'])  
print("Is 'b' in index?", 'b' in data)  
print("Keys:", list(data.index))  
print("Value at 'b':", data['b'])  
