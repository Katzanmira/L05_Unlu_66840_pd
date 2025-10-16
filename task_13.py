import pandas as pd
import numpy as np  

index = pd.MultiIndex.from_product([[2023, 2024], [1, 2, 3]], names=['Year', 'Visit'])  
columns = pd.MultiIndex.from_product([['Mehmet', 'Cengiz', 'Ozge', 'Fatma'], ['HR', 'Temp']])  
data = np.random.randint(60, 100, (6, 8)) 

df = pd.DataFrame(data, index=index, columns=columns)  
print("Medical DataFrame:\n", df)  
print("Health info of Cengiz:\n", df['Cengiz'])  
print("Temperature info of Cengiz:\n", df['Cengiz']['Temp'])  
