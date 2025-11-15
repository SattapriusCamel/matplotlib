import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("Company Sales Data.csv")
print(df)
xpoints = np.array(df.month_number)
ypoints = np.array(df.total_profit)
y2 = np.array(df.facecream)
y3 = np.array(df.facewash)
y4 = np.array(df.toothpaste)
y5 = np.array(df.bathingsoap)
y6 = np.array(df.shampoo)
y7 = np.array(df.moisturizer)
plt.plot(xpoints,ypoints, linestyle = 'dotted', marker = 'o', color = 'r', linewidth = 3, mec = 'black', ms = 12)
plt.xlabel("Month")
plt.ylabel("Total Profit")

plt.show()

plt.plot(xpoints,y2, marker='o', linewidth=3)
plt.plot(xpoints,y3, marker='o', linewidth=3)
plt.plot(xpoints,y4, marker='o', linewidth=3)
plt.plot(xpoints,y5, marker='o', linewidth=3)
plt.plot(xpoints,y6,  marker='o', linewidth=3)
plt.plot(xpoints,y7, marker='o', linewidth=3)
plt.legend(["Face Cream", "Face Wash", "Toothpaste", "Bathing Soap", "Shampoo", "Moisturizer"], loc="upper left")
plt.xlabel("Month")
plt.ylabel("Total Profit")
plt.show()

def findyearlyaverage(arr):
    total_sum = np.sum(arr)
    x = total_sum/12
    return round(x)

product_names = (['Face Cream', 'Face Wash'])
x1 = findyearlyaverage(y2)
x2 = findyearlyaverage(y3)
product_profit = ([x1,x2])

plt.barh(product_names,product_profit)
plt.title("Comparsion between the profit of Face Cream and the profit of Face Wash")
plt.ylabel("Names")
plt.xlabel("Average Profit per Month")
plt.show()
