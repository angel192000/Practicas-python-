import matplotlib.pyplot as plt

categories = ['Pozole', 'Gorditas', 'Sopes', 'Flautas', 'Tacos']
values = [10, 16, 20, 35, 8]

colors = ['blue', 'green', 'orange', 'red', 'gray']

plt.bar(categories, values, color=colors)

plt.xlabel('Categories')
plt.ylabel('Values')
plt.title('Colored Bar Graph')
plt.show()