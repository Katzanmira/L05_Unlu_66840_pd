import pandas as pd
import numpy as np  

data_MSU = {'State': ['Ottoman', 'Seljuk', 'Hun'],  
        'Population': [39500000, 29000000, 21500000],  
        'Area': [423967, 695662, 170312]}  

df = pd.DataFrame(data_MSU).set_index('State')  
df['Density'] = df['Population'] / df['Area']  
print("Modified DataFrame:\n", df)  
print("Selected Area Data:\n", df['Area'])  
print("Population > 15M:\n", df[df['Population'] > 15000000][['Area', 'Density']])  
