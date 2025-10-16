import pandas as pd
import numpy as np  

students_MSU = pd.Series(["Mehmet", "Ayse", "Ozge", "Numettin"], index=[2, 5, 7, 9])  
print("Series:\n", students_MSU)  
print("Element at index 5:", students_MSU.loc[5])  
print("Slice:\n", students_MSU.iloc[:2])  
