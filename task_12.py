import pandas as pd
import numpy as np  

letters = ['U', 'N', 'L', 'U']
df = pd.DataFrame(np.random.randint(1, 100, (4, 4)), columns=letters, index=letters)  
print("DataFrame:\n", df)  
print("Sum:\n", df.sum())  
print("Product:\n", df.prod())  
print("DataFrame minus first row:\n", df - df.iloc[0])  
