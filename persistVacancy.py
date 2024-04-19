import json

def to_json(obj):
    return obj.__dict__

class PersistVacancy:
    def __init__(self,file_name):
        self.file_name=file_name

    def save_book_records(self,vacancies):
        with open(self.file_name,"w") as file_ref: #opening file in write mode
            json.dump(vacancies,file_ref,default=to_json,indent=2) #dumping the vacobjs to a json file

    