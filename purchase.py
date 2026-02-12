import os
import pickle
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
x=dict()

Age=int(input("Enter the Age of the user: "))

EstimatedSalary=int(input("Enter the salary of the user: "))

x = {"Age": [Age], "EstimatedSalary": [EstimatedSalary]}
# absolute path handling (VERY IMPORTANT)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

pipe = pickle.load(open(os.path.join(BASE_DIR, "purchase_pipeline.pkl"), "rb"))

x_df=pd.DataFrame(x)
pred=pipe.predict(x_df)
print(pred)