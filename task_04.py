import pandas as pd

heights = {'Mehmet': 160, 'Cengiz': 175, 'Mursel': 168}  
weights = {'Mehmet': 55, 'Cengiz': 70, 'Mursel': 65}  

height_series = pd.Series(heights)  
weight_series = pd.Series(weights)

df = pd.DataFrame({'Height': height_series, 'Weight': weight_series})  
print(df)  
