class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education

    def introduce(self):
        if self.higher_education:
            education = "есть высшее образование"
        else:
            education = "высшего образования нет"
        print(f"Меня зовут {self.name}, я родился {self.birth_date}, по профессии {self.occupation}, {education}")


person1 = Person("Залкар", "15.11.2006", "бэкенд разработчик", False)
person2 = Person("Айбек", "02.07.1998", "врач", True)
person3 = Person("Нурлан", "07.08.2007", "дизайнер", False)

print(person1.name, person1.birth_date, person1.occupation, person1.higher_education)
print(person2.name, person2.birth_date, person2.occupation, person2.higher_education)
print(person3.name, person3.birth_date, person3.occupation, person3.higher_education)
print()

person1.introduce()
person2.introduce()
person3.introduce()