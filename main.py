from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import DataAnalyser, GpaAnalyser, CountryAnalyser


fm = FileManager("students.csv")
fm.check_file()
fm.create_output_folder()

dl = DataLoader("students.csv")
students = dl.load()
dl.preview()

base_analyser = DataAnalyser(students)
print(base_analyser)
base_analyser.analyse()

analysers = [GpaAnalyser(students), CountryAnalyser(students)]

print("------------------------------")
print("Running all analysers:")
print("------------------------------")

for analyser in analysers:
    print(analyser)
    analyser.analyse()
    analyser.print_results()

gpa_analyser = GpaAnalyser(students)
saver = ResultSaver(gpa_analyser.result, "output/result.json")
report = Report(gpa_analyser, saver)
report.generate()
