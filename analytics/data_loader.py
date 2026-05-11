import csv


class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        self.students = []
        try:
            with open(self.filename, "r", newline="") as file:
                reader = csv.DictReader(file)
                if reader.fieldnames is None:
                    print("The file is empty.")
                    return self.students
                for row in reader:
                    self.students.append(row)
        except FileNotFoundError:
            print("Cannot load data. File was not found.")
            return self.students

        if len(self.students) == 0:
            print("No student rows found.")
        else:
            print(str(len(self.students)) + " students loaded.")
        return self.students

    def preview(self):
        if len(self.students) == 0:
            print("No data to preview.")
            return

        print("Preview:")
        for student in self.students[:5]:
            print(student)
