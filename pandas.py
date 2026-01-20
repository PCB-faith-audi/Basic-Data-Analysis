import pandas as pd

# Creating DataFrame from a dictionary
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}

df = pd.DataFrame(data)
print(df)


# Read data from a CSV file
df = pd.read_csv('data.csv')


# Selecting columns
df['Age'] # Select the Age column

# Filtering rows
df[df['Age'] > 30] # Select rows where Age is greater than 30

# Adding/Removing columns
df['Salary'] = [70000, 80000, 90000] # Add a new column
df.drop('City', axis=1, inplace=True) # Remove the City column