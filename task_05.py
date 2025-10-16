import pandas as pd
import numpy as np  

data = np.random.rand(4, 3)  
df = pd.DataFrame(data, columns=['A', 'B', 'C'], index=['Row1', 'Row2', 'Row3', 'Row4'])  
print(df)  
