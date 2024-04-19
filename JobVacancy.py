"""
Implements the general (base) class for a job vacancy
"""

class JobVacancy:
    def __init__(self,job_code:str,position:str,mininum_qualifications:str,salary_offered:int):
        if not job_code or job_code.strip()=="":
            raise ValueError("Job code cannot be blank")
        self.job_code = job_code
        self.position = position.title()
        self.set_minimum_qualifications(mininum_qualifications)
        self.salary_offered = salary_offered

    def get_job_code(self):
        return self.job_code

    def set_minimum_qualifications(self,minimum_qualifications):
        if minimum_qualifications not in ["diploma","bachelors","masters","doctorate"]:
            raise ValueError("Minimum qualification entered is invalid")
        self.minimum_qualifications=minimum_qualifications

    def get_minimum_qualifications(self):
        return self.minimum_qualifications

    #to override str
    def __str__(self) -> str:
        return f"Job code:{self.get_job_code()}, Postion:{self.position}, Minimum qualifications:{self.get_minimum_qualifications()}, Salary offered:{self.salary_offered}"
        
    def compute_total_compensation(self):
        health_benefit=self.salary_offered*0.1
        travel_benefit=self.salary_offered*0.05
        compensation=self.salary_offered+health_benefit+travel_benefit
        return compensation
    #returns a float
    
    

    # Update the class definition as per the instructions in the print document
        

