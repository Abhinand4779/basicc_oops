from abc import ABC, abstractmethod

class employee(ABC):

    def __init__(self,name):
        self.name = name

        @abstractmethod
        def calcu_salary(self):
            pass

class fulltime(employee):
    def calcu_salary(self):
        return 30000

class parttime(employee):
    def calcu_salary(self):
        return 10000


class contracrt(employee):
    def calcu_salary(self):
        return 2000

emp1=fulltime("abhinand")

emp2 = parttime("akhil")

emp3 = contracrt("hari")

employees = [emp1,emp2,emp3]

for employee in employees:

    print("name=",employee.name)
    print("emp_type=",employee.__class__.__name__)
    print("salary=",employee.calcu_salary())