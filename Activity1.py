from abc import ABC, abstractmethod
class A(ABC):
    def __init__(self):
     self.a="A"
    def display(self):
        print(f"This is class A with attribute: {self.a}")
  
    def abstract_method2(self):
        pass
class C(A):
     
      def abstract_method2(self):
        print("This is the implementation of abstract method2 in class C")
        print(f"This is class C with attribute: {self.a}")
c=C() 
c.display() 
c.abstract_method2()


