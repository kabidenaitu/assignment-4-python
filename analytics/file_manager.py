import os


class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        if os.path.exists(self.filename):
            print(self.filename + " found.")
            return True
        print(self.filename + " was not found.")
        return False

    def create_output_folder(self):
        if not os.path.exists("output"):
            os.mkdir("output")
            print("output folder created.")
        else:
            print("output folder already exists.")
