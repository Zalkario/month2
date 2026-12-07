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


class Classmate(Person):
    def __init__(self, name, birth_date, occupation, higher_education, group_name):
        super().__init__(name, birth_date, occupation, higher_education)
        self.group_name = group_name

    def introduce(self):
        print(f"Привет, меня зовут {self.name}, я одногруппник Залкара, я родился {self.birth_date}, "
              f"по профессии {self.occupation}, мы учимся в группе {self.group_name}")


class Friend(Person):
    def __init__(self, name, birth_date, occupation, higher_education, hobby):
        super().__init__(name, birth_date, occupation, higher_education)
        self.hobby = hobby

    def introduce(self):
        print(f"Привет, меня зовут {self.name}, я друг Залкара, я родился {self.birth_date}, "
              f"по профессии {self.occupation}, мое хобби - {self.hobby}")


classmate1 = Classmate("Бектур", "10.04.2005", "бариста", False, "Backend 52")
classmate2 = Classmate("Адилет", "22.08.2003", "продавец", False, "Backend 52")
friend1 = Friend("Алмаз", "05.12.2000", "программист", True, "футбол")
friend2 = Friend("Эмир", "17.01.2006", "таксист", False, "игры")

classmate1.introduce()
classmate2.introduce()
friend1.introduce()
friend2.introduce()