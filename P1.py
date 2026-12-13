import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

df = pd.read_excel("./Ecommerce_Orders_200.xlsx")
pd.set_option("display.max_rows",None)
pd.set_option("display.max_columns",None)
print(df)