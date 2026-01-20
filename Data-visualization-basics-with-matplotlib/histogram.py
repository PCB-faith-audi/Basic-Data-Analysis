import matplotlib.pyplot as plt

# Plotting a histogram for age
df['Age'].plot(kind='hist', bins=10)
plt.xlabel('Age')
plt.title('Age Distribtion')
plt.show()