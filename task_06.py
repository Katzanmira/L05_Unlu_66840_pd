import pandas as pd
import numpy as np  

dtype = [('Name', 'U10'), ('Age', 'i4'), ('Score', 'f4')]  
data = np.array([('Mehmet', 23, 73.0), ('Ozge', 21, 90.5)], dtype=dtype)  
df = pd.DataFrame(data)  
print(df)  
