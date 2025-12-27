class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects = set()

    def __repr__(self):
        return f"{self.first_name} {self.last_name}"


def create_schedule(subjects, teachers):
    remaining_subjects = set(subjects)
    schedule = []

    while remaining_subjects:
        best_candidate = None
        best_candidate_coverage = set()

        for teacher in teachers:
            current_coverage = teacher.can_teach_subjects.intersection(remaining_subjects)

            if not current_coverage:
                continue

            if best_candidate is None:
                best_candidate = teacher
                best_candidate_coverage = current_coverage
            else:
                if len(current_coverage) > len(best_candidate_coverage):
                    best_candidate = teacher
                    best_candidate_coverage = current_coverage
                elif len(current_coverage) == len(best_candidate_coverage):
                    if teacher.age < best_candidate.age:
                        best_candidate = teacher
                        best_candidate_coverage = current_coverage

        if best_candidate is None:
            return None

        best_candidate.assigned_subjects = best_candidate_coverage
        schedule.append(best_candidate)

        remaining_subjects -= best_candidate_coverage

    return schedule


if __name__ == '__main__':
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}

    teachers = [
        Teacher("Олександр", "Іваненко", 45, "o.ivanenko@example.com", {'Математика', 'Фізика'}),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", {'Хімія'}),
        Teacher("Сергій", "Коваленко", 50, "s.kovalenko@example.com", {'Інформатика', 'Математика'}),
        Teacher("Наталія", "Шевченко", 29, "n.shevchenko@example.com", {'Біологія', 'Хімія'}),
        Teacher("Дмитро", "Бондаренко", 35, "d.bondarenko@example.com", {'Фізика', 'Інформатика'}),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", {'Біологія'})
    ]

    schedule = create_schedule(subjects, teachers)

    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")