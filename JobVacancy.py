"""
Implements the general (base) class for a job vacancy
"""

class JobVacancy:
    def __init__(self, jobCode, position, mininumQualifications, salaryOffered):
        self.jobCode = jobCode
        self.position = position
        self.mininumQualifications = mininumQualifications
        self.salaryOffered = salaryOffered

    # Update the class definition as per the instructions in the print document

