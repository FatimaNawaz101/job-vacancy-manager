"""
Implements interaction with the end user and drives the application logic
"""
import JobVacancy
import ContractJobVacancy
class JobVacancyApp:
    def main(self):
        # Update the class definition as per the instructions in the print document
        print("Job Vacancy manager- Fatima Nawaz")
        job_vacancies=[]#empty list which will contain objects of job vcanacy and contract job vacancy class
        while True:
            print("1.Add a regular job vacancy to collection",
                  "2.Add a contract job vacancy to the collection",
                  "3.Show total compensation for a job",
                  "4.Exit")



if __name__=="__main__":
    appObj=JobVacancyApp()
    appObj.main()