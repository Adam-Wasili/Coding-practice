import matplotlib.pyplot as plt

#data
years = [2019, 2020, 2021, 2022, 2023]
sales = [150, 300, 250, 305, 100]

#create chart
plt.plot(years, sales, marker='0', color='blue')
plt.title(" COMPONY SALES OVER TIME ")
plt.xlable(" year")
plt.ylable(" sales (in thousand")
plt.grid(True)
plt.show()