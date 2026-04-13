import csv
import random
from faker import Faker

fake = Faker('uk_UA')

male_patronymics = ["Іванович","Петрович","Сергійович","Андрійович","Олегович",
                    "Юрійович","Дмитрович","Максимович","Павлович","Степанович",
                    "Тарасович","Ігорович","Романович","Богданович","Васильович",
                    "Григорович","Леонідович","Миколайович","Володимирович","Олександрович"]

female_patronymics = ["Іванівна","Петрівна","Сергіївна","Андріївна","Олегівна",
                      "Юріївна","Дмитрівна","Максимівна","Павлівна","Степанівна",
                      "Тарасівна","Ігорівна","Романівна","Богданівна","Василівна",
                      "Григорівна","Леонідівна","Миколаївна","Володимирівна","Олександрівна"]

with open("employees.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Прізвище","Ім’я","По батькові","Стать","Дата народження",
                     "Посада","Місто","Адреса","Телефон","Email"])

    for i in range(500):
        gender = "Чоловік" if i < 300 else "Жінка"

        if gender == "Чоловік":
            first = fake.first_name_male()
            last = fake.last_name_male()
            pob = random.choice(male_patronymics)
        else:
            first = fake.first_name_female()
            last = fake.last_name_female()
            pob = random.choice(female_patronymics)

        writer.writerow([
            last,
            first,
            pob,
            gender,
            fake.date_between(start_date='-80y', end_date='-14y'),
            fake.job(),
            fake.city(),
            fake.address(),
            fake.phone_number(),
            fake.email()
        ])

print("OK")
print("START PROGRAM 1")