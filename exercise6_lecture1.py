#Exercise Lecture 1 

#Exercise 6
# exercise6.py

#Install libraries 
reticulate::py_install(c("pandas", "matplotlib", "scikit-learn"), python = "C:/Users/Mohamed/Desktop/python.exe")
# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

# Load the iris dataset
iris = load_iris()
# Convert to a pandas DataFrame
df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
df['species'] = pd.Categorical.from_codes(iris.target, iris.target_names)

# 1. Compute the average petal length per species
avg_petal_length = df.groupby('species')['petal length (cm)'].mean()
print("Average petal length per species:")
print(avg_petal_length)

# 2. Make a histogram of sepal lengths
plt.hist(df['sepal length (cm)'], bins=15, color='skyblue', edgecolor='black')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Frequency')
plt.title('Histogram of Sepal Lengths')
plt.show()
