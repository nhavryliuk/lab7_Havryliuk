import pandas as pd
from datetime import datetime

try:
    df = pd.read_csv("employees.csv")
except:
    print("Помилка відкриття CSV")
    exit()

def age(b):
    b = pd.to_datetime(b)
    return datetime.now().year - b.year

df["Вік"] = df["Дата народження"].apply(age)

try:
    with pd.ExcelWriter("employees.xlsx") as writer:
        df.to_excel(writer, sheet_name="all", index=False)

        df[df["Вік"] < 18].to_excel(writer, "younger_18", index=False)
        df[(df["Вік"] >= 18) & (df["Вік"] <= 45)].to_excel(writer, "18-45", index=False)
        df[(df["Вік"] > 45) & (df["Вік"] <= 70)].to_excel(writer, "45-70", index=False)
        df[df["Вік"] > 70].to_excel(writer, "older_70", index=False)

    print("OK")
except:
    print("Помилка створення XLSX")