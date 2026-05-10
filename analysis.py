import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Import Libraries
# 2. Load Dataset
df = pd.read_csv('chatgpt_user_productivity_dataset_300.xlsx - Sheet1.csv')

# 3. Explore Data
print(df.info())
print(df.head())

# --- Task 2: Univariate Analysis ---

# 4. Histogram for the Age attribute
plt.figure(figsize=(8, 5))
plt.hist(df['Age'], bins=12, color='skyblue', edgecolor='black')
plt.title('Distribution of Age')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.savefig('histogram_age.png')

# 5. Box plot (Daily Usage Hours)
plt.figure(figsize=(6, 6))
plt.boxplot(df['Daily_Usage_Hours'])
plt.title('Box Plot of Daily Usage Hours')
plt.ylabel('Hours')
plt.savefig('boxplot_usage.png')

# 6. Bar Chart (Profession)
plt.figure(figsize=(8, 5))
df['Profession'].value_counts().sort_values(ascending=False).plot(kind='bar', color='lightgreen')
plt.title('User Count by Profession')
plt.xlabel('Profession')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('bar_profession.png')

# --- Task 3: Bivariate Analysis ---

# 7. Scatter Plot (Age vs Daily Usage Hours)
plt.figure(figsize=(8, 5))
plt.scatter(df['Age'], df['Daily_Usage_Hours'], alpha=0.6, color='coral')
plt.title('Scatter Plot: Age vs Daily Usage Hours')
plt.xlabel('Age')
plt.ylabel('Daily Usage Hours')
plt.savefig('scatter_age_usage.png')

# 8. Box Plot (Seaborn) - Productivity Level vs Daily Usage Hours
plt.figure(figsize=(8, 5))
sns.boxplot(x='Productivity_Level', y='Daily_Usage_Hours', data=df, palette='pastel')
plt.title('Daily Usage Hours by Productivity Level')
plt.savefig('seaborn_boxplot.png')

# 9. Grouped Bar Chart - Profession vs Productivity Level
plt.figure(figsize=(10, 6))
grouped_data = df.groupby(['Profession', 'Productivity_Level']).size().unstack()
grouped_data.plot(kind='bar', stacked=False, figsize=(10, 6))
plt.title('Productivity Level across Different Professions')
plt.xlabel('Profession')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.legend(title='Productivity')
plt.tight_layout()
plt.savefig('grouped_bar.png')

# --- Task 4: Multivariate Analysis ---

# 10. Heatmap (Correlation of Numeric Columns)
plt.figure(figsize=(8, 6))
numeric_df = df.select_dtypes(include=['int64', 'float64'])
sns.heatmap(numeric_df.corr(), annot=True, cmap='YlGnBu', fmt=".2f")
plt.title('Correlation Heatmap')
plt.savefig('heatmap.png')

# --- Task 5: Advanced ---

# 11. Pair Plots
pp = sns.pairplot(df, hue='Productivity_Level', palette='bright')
pp.savefig('pairplot.png')