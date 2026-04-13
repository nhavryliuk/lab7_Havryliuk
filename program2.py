import pandas as pd
from datetime import datetime

df = pd.read_csv("employees.csv")

# рахуємо вік
def age(birth):
    birth = pd.to_datetime(birth)
    return datetime.now().year - birth.year

df["Вік"] = df["Дата народження"].apply(age)

try:
    with pd.ExcelWriter("employees.xlsx") as writer:

        # 1. всі
        df.to_excel(writer, sheet_name="all", index=False)

        # 2. <18
        df[df["Вік"] < 18].to_excel(writer, sheet_name="younger_18", index=False)

        # 3. 18-45
        df[(df["Вік"] >= 18) & (df["Вік"] <= 45)].to_excel(writer, sheet_name="18-45", index=False)

        # 4. 45-70
        df[(df["Вік"] > 45) & (df["Вік"] <= 70)].to_excel(writer, sheet_name="45-70", index=False)

        # 5. 70+
        df[df["Вік"] > 70].to_excel(writer, sheet_name="older_70", index=False)

    print("OK")

except:
    print("Помилка створення XLSX")