import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

try:
    df = pd.read_csv("employees.csv")
    print("OK")
except:
    print("Помилка CSV")
    exit()

def age(b):
    b = pd.to_datetime(b)
    return datetime.now().year - b.year

df["Вік"] = df["Дата народження"].apply(age)

# стать
gender_counts = df["Стать"].value_counts()
print(gender_counts)

gender_counts.plot(kind="bar")
plt.title("Стать")
plt.show()

# вікові категорії
bins = [0,18,45,70,200]
labels = ["<18","18-45","45-70","70+"]
df["Категорія"] = pd.cut(df["Вік"], bins=bins, labels=labels)

age_counts = df["Категорія"].value_counts()
print(age_counts)

age_counts.plot(kind="bar")
plt.title("Вік")
plt.show()

# стать + вік
combo = df.groupby(["Категорія","Стать"]).size().unstack()
print(combo)

combo.plot(kind="bar")
plt.title("Стать + Вік")
plt.show()