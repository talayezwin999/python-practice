class Student:
    def __init__(self, name):
        self.__name = name
        self.__scores = {}

    def add_scores(self, subject, score):
        self.__scores[subject] = score

    def show_scores(self):
        print('NAME:', self.__name)
        print('SCORES:', self.__scores)

    def calculate_average(self):
        total = sum(self.__scores.values())
        count = len(self.__scores)

        if count == 0:
            return 0

        return total / count


s1 = Student("Talay")

s1.add_scores("Math", 80)
s1.add_scores("English", 90)
s1.add_scores("Python", 100)

s1.show_scores()
print("Average:", s1.calculate_average())