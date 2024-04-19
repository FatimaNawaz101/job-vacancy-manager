"""
Implements interaction with the end user and drives the application logic
"""
import JobVacancy
import ContractJobVacancy
import persistVacancy
class JobVacancyApp:
    def main(self):
        # Update the class definition as per the instructions in the print document
        persistance_helper=persistVacancy.PersistVacancy("vacancies.json")
        self.job_vacancies=[]#empty list which will contain objects of job vcanacy and contract job vacancy class
        while True:
            try:
                print("Job Vacancy manager- Fatima Nawaz")
                print("1.Add a regular job vacancy to collection",
                      "2.Add a contract job vacancy to the collection",
                      "3.Show total compensation for a job",
                      "4.Exit",
                      sep="\n")
                choice=int(input("Enter your choice: "))
                if choice==1:#create a regular job vacancy
                    self.create_reg_vacancy()
                elif choice==2: #create a contract job vacancy
                    self.create_contract_vacancy()
                elif choice==3: #show job details
                    self.show_vacancy_details()
                elif choice==4:#exit from loop
                    print("Exiting...")
                    exit()
                persistance_helper.save_book_records(self.job_vacancies)
                
            except Exception as ex:
                print("An unexpected error occurred!")
                print(ex)

    def create_reg_vacancy(self):
        j_code=input("Enter the job code: ")
        position=input("Enter the position for the regular vacancy: ")
        min_qual=input("Enter the minimum qualification required: ")
        sal_offer=int(input("Enter the salary offered: "))
        regObj=JobVacancy.JobVacancy(j_code,position,min_qual,sal_offer)
        self.job_vacancies.append(regObj)
        print(f"A regular job vacancy instance has been created for position {position.title()} with a minimum qualification requirement of {min_qual.title()} at salary ${sal_offer}")

    def create_contract_vacancy(self):
        j_code=input("Enter the job code: ")
        position=input("Enter the position for the contract vacancy: ")
        min_qual=input("Enter the minimum qualification required: ")
        sal_offer=int(input("Enter the salary offered: "))
        con_duration=int(input("Enter the duration of contract: "))
        conObj=ContractJobVacancy.ContractJobVacancy(j_code,position,min_qual,sal_offer,con_duration)
        self.job_vacancies.append(conObj)
        print(f"A contract job vacancy instance has been created for position {position.title()} with a minimum qualification requirement of {min_qual.title()} at salary ${sal_offer} for {con_duration} months/years")

    def show_vacancy_details(self):
        job_code=int(input("Enter the code for the job vacancy you are looking for: "))
        for vacObj in self.job_vacancies:
            if job_code==vacObj.get_job_code():
                print(vacObj)
                print(f"The compensation for the job is: {vacObj.compute_total_compensation()}")
            else:
                print("No job vacancy found for the code entered")





if __name__=="__main__":
    appObj=JobVacancyApp()
    appObj.main()