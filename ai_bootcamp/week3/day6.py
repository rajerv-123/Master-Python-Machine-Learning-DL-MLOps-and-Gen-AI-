# data visualization with matplotlib and seaborn
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
# Basic plotting with matplotlib

# x = [1, 2, 3, 4, 5]
# y = [2, 3, 5, 7, 11]
# plt.plot(x, y)
# plt.show()

# # Line plot with labels and title
# plt.plot([1,2,3],[10,20,30],label="Trend", color='green', marker='o')
# plt.title("Line Plot Example")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.legend()
# plt.show()



# Bar chart with matplotlib
# x = ['A', 'B', 'C', 'D']
# y = [10, 20, 30, 40]
# plt.bar(x, y)
# plt.title("Bar Chart Example")
# plt.xlabel("Categories")
# plt.ylabel("Values")
# plt.show()


# Histogram with matplotlib

# data = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 5]
# plt.hist(data, bins=5 , color='blue', edgecolor='black')
# plt.title("Histogram Example")
# plt.xlabel("Value")     
# plt.ylabel("Frequency")
# plt.show()



# Scatter plot with matplotlib
# x = [5, 7, 8, 7, 2, 17, 2, 9, 4, 11]
# y = [99, 86, 87, 88, 100, 86, 103, 87, 94, 78]
# plt.scatter(x, y, color='red')
# plt.title("Scatter Plot Example")
# plt.xlabel("X-axis")        
# plt.ylabel("Y-axis")
# plt.show()




data = np.random.rand(5,5)
sns.heatmap(data,annot=True, fmt=".2f", cmap='coolwarm')
plt.title("Heatmap Example")
plt.show()