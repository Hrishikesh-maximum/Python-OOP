class person:
    def PersonInfo(self, name, age):
        self.name = name
        self.age = age


class company:
    def CompanyInfo(self, company_name, company_location):
        print("Company Name is :", company_name)
        print("Company Location is :", company_location)


class employee(person, company):
    def employeeinfo(self, salary, skills):
        print("inside  employee class")
        print("salary:", salary, "skills:", skills)


employee1 = employee()
employee1.PersonInfo("Hrishikesh", 25)
employee1.CompanyInfo("Google", "Bangalore")
employee1.employeeinfo(100000, "Python, Java, C++")
