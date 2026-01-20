# adding labels and title
plt.xlable('City')
plt.ylable('Average Age')
plt.title('Average Age by City')


# Color and style
df['Age'].plot(kind='line', color='skyblue', edgecolor='black', linestyle='--', linewidth=2)