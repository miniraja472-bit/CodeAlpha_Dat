import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
#online data loading 
url="https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df=pd.read_csv(url)
# first five line see 
print(" ---data information ---")
print(df.info())
#check null space
print ("\n--- missing value ---") 
print(df.isnull().sum())
#task2 ;data visualization 
print ("\n---generating chart---")
plt.figure(figsize = (8,5))
sns.countplot(data=df, x='Survived',palette='viridis')
plt.xlabel('Survived(0=no,1=yes)')
plt.ylabel('Number ofpassengers')
plt.title('Titanic Survival count')
# task 3
print("\n---Analysis:Survival by passenger Class---  ")
plt.figure(figsize=(8,5))
sns.countplot(data=df,x='Pclass',hue='Survived',palette='magma')
plt.title('Survival count by passenger class')
plt.xlabel(' passenger class (1=Elite,2=Middle,3=Economy)')
plt.ylabel('Number of passenger ')
plt.legend(title='Survived',labels=['No','yes'])
#task no 4 gender 
print("\n---Analysis:Survival by Gender---  ")
plt.figure(figsize=(8,5))
# gender survival to  see effect 
sns.countplot(data=df,x='Sex',hue='Survived',palette='Set2')
plt.title('Survival count by Gender')
plt.xlabel(' Gender (Male vs Female)')
plt.ylabel('Number of passenger ')
plt.legend(title='Survived',labels=['No','yes'])
plt.show()
