#initiate a class
class employee:
    #constructor dunder method
    def __init__(self):
        print("Started executing the attribute/Data")
        self.id = 123
        self.salary = 50000
        self.designation = "SDE"
        print("Attrigutes have been been innitialized")

    def travel(self,destination):
        print(" this travel method is called manually")
        print (f"Employee is travelling to {destination}")    
#create an ojbect of the class
sam=employee()
#print(sam.id)
sam.travel("kerela")
print(type(sam))

