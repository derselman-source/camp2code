import json
from collections import UserList


class MyListDB(UserList):
    """Extends a UserList in order to allow reading data from a json and saving to a json
    Provides the same functionality as usual lists"""

    def __init__(self, filename_json=None):
        """Constructor: Reads data from specific json file containing lists of dictionaries
        and creates a list containing these dictionaries"""
        if filename_json:
            self.filename_json = filename_json
            with open(
                r"C:\Users\vennt\Desktop\Projekte\00_Gitlab\datascience-vw_audi_camp2code-training_content_development\17_Web_Development_Flask2\04_Übungen_CM17\datamodel.json",
                "r",
                encoding="utf-8",
            ) as f:
                data = json.load(f)
        else:
            data = []
        super().__init__(data)

    def save_to_file(self, filename=None):
        """Saves the current state to a json file"""
        json_string = json.dumps(self.data)
        with open(filename or self.filename_json, "w") as outfile:
            outfile.write(json_string)

    def delete_by_index(self, index):
        del self.data[index]

    def refresh(self):
        with open(self.filename_json, "r", encoding="utf-8") as f:
            self.data = json.load(f)


if __name__ == "__main__":
    db = MyListDB(filename_json="datamodel.json")
    print(type(db))
    print(db)
