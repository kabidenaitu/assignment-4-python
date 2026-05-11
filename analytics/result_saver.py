import json
import os


class ResultSaver:
    def __init__(self, result, filename):
        self.result = result
        self.filename = filename

    def save_json(self):
        folder = os.path.dirname(self.filename)
        if folder != "" and not os.path.exists(folder):
            os.mkdir(folder)

        with open(self.filename, "w") as file:
            json.dump(self.result, file, indent=4)

        print("Result saved to " + self.filename)
