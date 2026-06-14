# Now, create another script that also declares a derived class with a
# method that once again overrides the same method in the base class
from Person import *

class Hombre(Person):
  '''A derived class to define Hombre properties.'''
  def speak(self,msg):
    print(self.name,':\n\tHola!',msg)