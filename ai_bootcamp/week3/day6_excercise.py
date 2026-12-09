import matplotlib.pyplot as plt
import seaborn as sns

# Line plot
# years = [2015, 2016, 2017, 2018, 2019]
# sales = [100, 150, 200, 250, 300]
# plt.plot(years, sales, marker='o', color='blue')
# plt.title("Sales Over Years")
# plt.xlabel("Year")
# plt.ylabel("Sales")
# plt.show()


# Bar chart
# categories = ['A', 'B', 'C', 'D']
# values = [10, 20, 30, 40]
# plt.bar(categories, values)
# plt.title("Bar Chart Example")
# plt.xlabel("Categories")
# plt.ylabel("Values")
# plt.show()


# Histogram
# data = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 5]
# plt.hist(data, bins=5)
# plt.title("Histogram Example")
# plt.xlabel("Value")
# plt.ylabel("Frequency")
# plt.show()

# Scatter plot
x = [5, 7, 8, 7, 2]
y = [99, 86, 87, 88, 100]
plt.scatter(x, y, color='red')
plt.title("Scatter Plot Example")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()
