class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):
        for key in self.result:
            print(str(key) + ": " + str(self.result[key]))

    def __str__(self):
        return "DataAnalyser: base class, " + str(len(self.students)) + " students"


class GpaAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        if len(self.students) == 0:
            self.result = {
                "total_students": 0,
                "average_gpa": 0,
                "max_gpa": 0,
                "min_gpa": 0,
                "high_performers": 0
            }
            return

        gpas = []
        high_performers = 0

        for student in self.students:
            gpa = float(student["GPA"])
            gpas.append(gpa)
            if gpa > 3.5:
                high_performers += 1

        self.result = {
            "total_students": len(self.students),
            "average_gpa": round(sum(gpas) / len(gpas), 2),
            "max_gpa": max(gpas),
            "min_gpa": min(gpas),
            "high_performers": high_performers
        }

    def print_results(self):
        print("==============================")
        print("GPA ANALYSIS REPORT")
        print("==============================")
        super().print_results()
        print("==============================")

    def __str__(self):
        return "GpaAnalyser: GPA Statistics, " + str(len(self.students)) + " students"


class CountryAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        countries = {}

        for student in self.students:
            country = student["country"]
            if country in countries:
                countries[country] += 1
            else:
                countries[country] = 1

        sorted_countries = sorted(countries.items(), key=lambda item: item[1], reverse=True)

        self.result = {
            "total_students": len(self.students),
            "total_countries": len(countries),
            "top_3": sorted_countries[:3],
            "all_countries": countries
        }

    def print_results(self):
        print("==============================")
        print("COUNTRY ANALYSIS REPORT")
        print("==============================")
        super().print_results()
        print("==============================")

    def __str__(self):
        return "CountryAnalyser: Country Analysis, " + str(len(self.students)) + " students"
