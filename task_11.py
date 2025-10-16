import pandas as pd
import numpy as np  

df1 = pd.DataFrame(np.random.randint(1, 100, (3, 3)), columns=['A', 'B', 'C'])  
df2 = pd.DataFrame(np.random.randint(1, 100, (3, 3)), columns=['A', 'B', 'C'])  
print("DataFrame 1:\n", df1)  
print("DataFrame 2:\n", df2)  
print("Sum:\n", df1 + df2)  
print("Product:\n", df1 * df2)  
