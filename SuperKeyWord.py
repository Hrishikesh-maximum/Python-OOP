class company:
    def GetCompanyName(self):
        return "Google"


class employee(company):
    def info(self):
        c_name = super().GetCompanyName()
        print("Hrishikehs works at :", c_name)


employee1 = employee()
employee1.info()