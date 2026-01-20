import matplotlib.pyplot as plt

# Plotting a bar chart for age by city
df.groupby('City')['Age'].mean().plot(kind='bar')
plt.xlabel('City')
plt.ylabel('Average Age')
plt.title('Average Age by City')
plt.show()