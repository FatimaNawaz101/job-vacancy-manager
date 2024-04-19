"""
Implements the specialized (derived) class for a contract job vacancy
"""
import JobVacancy
class ContractJobVacancy(JobVacancy.JobVacancy):
    # Update the class definition as per the instructions in the print document
    def __init__(self, job_code: str, position: str, mininum_qualifications: str, salary_offered: int,contract_duration:int):
        super().__init__(job_code, position, mininum_qualifications, salary_offered)
        self.contract_duration=contract_duration

    def __str__(self) -> str:
        return f"{super().__str__()}, Contract duration:{self.contract_duration}"
    
    def compute_total_compensation(self):
        health_benefit=self.salary_offered*0.1
        compensation=self.salary_offered+health_benefit
        return compensation
   
