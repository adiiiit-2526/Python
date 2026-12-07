class Employee:
    a = 1
    
    @classmethod
    def show(cls):
        print(f"The class attribute of a is {cls.a}")

    # @property is used to access a method like an attribute (variable).
    # It is mainly used in classes to control how we get or set the values of attributes.
    @property 
    def name(self):
        return f"{self.fname} {self.lname}"
    # @setter is used with @property to change or update the value of 
    # an attribute using normal assignment syntax.
    @name.setter
    def name (self,value):
        self.fname = value.split(" ")[0]
        self.lname = value.split(" ")[1]

e = Employee()
e.a = 45

e.name = "Harry Khan"
print(e.fname, e.lname)

e.show()