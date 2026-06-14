# Next, create a script that declares a derived class with a method that
# overrides the second base class method
from Person import *

class Man(Person):
  '''A derived class to define Man properties.'''
  def speak(self, msg):
    print(self.name,':\n\tHello!', msg)
