# import numpy as np


# grades= [55, 78, 92, 46, 88]

# # This will multiply each element by 5
# results= []

# for i in range(len(grades)):
#     grades[i] = grades[i] + 5
#     if grades[i]>=60:
#         results.append("True")
#     else:
#         results.append("False")

# print(results)
        

import pandas as pd
import matplotlib.pyplot as plt

# data = {
#     "Product": ["Apples", "Bananas", "Spinach", "Carrots", "Cherries"],
#     "Category": ["Fruit", "Fruit", "Veg", "Veg", "Fruit"],
#     "Price": [1.20, 0.50, 1.10, 0.60, 2.50],
#     "Stock": [100, 50, 200, 150, 20]
# }
# inventory = pd.DataFrame(data)

# # inventory= inventory.groupby("Category").agg({"Stock":"sum", "Price":"mean"}).reset_index()
# print (inventory.info())

# # Plotting the data
# plt.boxplot(inventory["Stock"], vert=True, patch_artist=True)
# plt.xticks([1], ["Stock"])
# plt.ylabel("Stock Quantity")
# plt.title("Inventory Analysis")
# plt.show()


# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt

# raw_data = {
#     "Transaction_ID": [101, 102, 103, 104, 105, 106],
#     "Category": ["Electronics", "Clothing", "Electronics", "Clothing", "Grocery", "Grocery"],
#     "Sales": [500, 30, 1200, np.nan, 40, 60], # Note the missing value (NaN)!
#     "Profit": [50, 5, 120, 2, 4, 6]
# }

# df = pd.DataFrame(raw_data)

# df["Sales"]= df["Sales"].fillna(0)
# print(df.info())


# Visualize:
