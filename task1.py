from abc import ABC,abstractmethod
class Payable:
    @abstractmethod
    def processSalary(self):
        pass
class Employee(ABC):
    def __init__(self,id,name,salary):
        self.id = id
        self.name = name
        self.salary = salary
    def displayDetails(self):
        print('employee id:',self.id)
        print('employee name:',self.name)
        print('employee salary:',self.salary)
    def calculateBonus(self):
        pass
class FulltimeEmployee(Employee,Payable):
    def __init__(self,id,name,salary,bonusPercentage):
        super().__init__(id,name,salary)
        self.bonusPercentage = bonusPercentage
    def calculateBonus(self):
        bonus =self.salary * (self.bonusPercentage/100)
        return bonus
    
    def processSalary(self):
        total = self.salary + self.calculateBonus()
        print('total salary with bonus:',total)
class ParttimeEmployee(Employee,Payable):
    def __init__(self,id,name,salary,hoursWorked,hourlyRate):
        self.hoursWorked = hoursWorked
        self.hourlyRate = hourlyRate
        super().__init__(id,name,salary)
    def calculateBonus(self):
        bonus = self.hoursWorked * self.hourlyRate * 0.10
        return bonus
    def processSalary(self):
        total = self.salary + self.calculateBonus()
        print('total salary:',self.salary)
if __name__ == "__main__":
    emp1 = FulltimeEmployee(1,'harshi',50000,10)
    emp2 = ParttimeEmployee(2,'rohitha',20000,20,15)
    Employee = [emp1, emp2]
    for emp in Employee:
        print('Employee Details:')
        emp.displayDetails()
        print('Bonus:', emp.calculateBonus())
        emp.processSalary()
 