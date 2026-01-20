# Filtering Data

# basic filtering
# Get rows where Age is greater than 30
df_filtered = df[df['Age'] > 30]

# multiple conditions
# Get rows where Age is greater than 30 and City is 'New York'
df_filtered = df[(df['Age'] > 30) & (df['City'] == 'New York')]

# sorting data
# sorting by columns
df_sorted = df.sort_values(by='Age', ascending=True) # Sort by Age in ascending order

# sorting by multiple columns
df_sorted = df.sort_values(by=['City', 'Age'], ascending=[True, False])


# Aggregating Data
# group by
grouped = df.groupby('City').agg({'Age': 'mean', 'Name': 'count'}) # Get average Age per City
print(grouped)

# summary statistics
df['Age'].mean() # Mean of Age column
df['Age'].median() # Median of Age column
df['Age'].std() # Standard deviation of Age column
df['Age'].sum() # Sum of Age column
df['Age'].min() # Minimum of Age column
df['Age'].max() # Maximum of Age column 