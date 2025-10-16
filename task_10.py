import pandas as pd
import numpy as np  

s1 = pd.Series(np.random.randint(1, 100, 5))  
s2 = pd.Series(np.random.randint(1, 100, 5))  
print("Series 1:\n", s1)  
print("Series 2:\n", s2)  
print("Sum:\n", s1 + s2)  
print("Product:\n", s1 * s2)  
