# --------------------------------------------------------------------------------------------------
# Object Oriented Programming (OOP):
#   A programming paradigm that organizes code around Objects.
#
#   Objects combine:
#       Attributes: data that describes the object (its state).
#       Methods:    functions that define what the object can do (its behavior).
#
#   Class:      A blueprint that defines the attributes and methods
#               that its instances can have.
#   Object:     An instance created from a class.
#
#   OOP helps organize code, reuse functionality, and manage complexity.
#
# Programming paradigms:
#   1. Procedural:
#       Organizes a program as a sequence of instructions or steps.
#       Example: following a recipe.
#
#   2. Functional:
#       Organizes a program around functions and the transformation
#       of data. Functions are treated as first-class objects.
#
#   3. Object-Oriented:
#       Organizes a program around objects that combine data and behavior.
#
# Python is a multi-paradigm programming language.
# It supports procedural, functional, and object-oriented programming.
#
# Everything in Python is an object.
# --------------------------------------------------------------------------------------------------
# Class Syntax and info:
#   Blueprint or constructor of the object, defined with the keyword 'class'.
#
#   class name should be written in PascalCase (UpperCamelCase) style.
#   class instantiate means instance (object) creation of a class.
#   By creating a class object, Python makes the following steps:
#       1. Python uses __new__ to create the instance.
#       2. Python then calls __init__ to initialize the instance (attributes initialization).
#
#   Note: within the class 'self' refers to the current instance of the class.
#   'self' can be named anything.
#
# Instance Attributes and Class Attributes:
#   1. Instance Attributes:
#       Belong to a specific object (instance).
#       Usually defined inside __init__ using self.
#
#   2. Class Attributes:
#       Defined directly inside the class, outside its methods.
#       Shared by all instances unless an instance overrides them.
#       Hint:
#       __class__:
#           Attribute that provides the class object of an instance.
#           __class__.__name__ returns the class name.
#
# Methods Types
#   1. Instance Methods:
#       works with an individual instance of the class
#       takes 'self' as the first parameter which points to the instance
#       can have more than one input parameter (like any function)
#       can freely access the class' attributes, other methods, and the class itself
#   2. Class Methods:
#       marked with @classmethod decorator
#       works with the class itself not the instances
#       takes 'cls' parameter not 'self' to point to the class not the instance
#       can be called through the class or an instance
#       commonly used to access or modify class-level data
#   3. Static Methods:
#       marked with @staticmethod decorator
#       works independently of class instances
#       does not need class instantiation to be called
#       Can accept normal parameters
#       Can be called through the class or an instance
#       Useful for utility functions related to the class
#   4. Magic Methods (Dunder Methods):
#       Special methods with double underscores before and after their names.
#       Python calls them automatically in response to certain operations.
#
#       __str__:
#           Defines the human-readable representation of an object.
#           Called by print() and str().
#
#       __repr__:
#           Defines the developer-oriented representation of an object.
#           Called by repr().
#
#       __len__:
#           Defines what len(object) should return.
#
#   Syntax:
#       class ClassName:
#           [class attributes if any are defined]
#
#           def __init__(self,...):
#               ...
#               [instance attributes initialzation using class constructor]
#               ...
#
#           def get/set_instance_methods(self,...):
#               [instance methods]
#               ...
#
#           @classmethod
#           def my_class_method(cls):
#               [class methods]
#               ...
# --------------------------------------------------------------------------------------------------

print('OOP Basics:\n')

class MemberBasic:
    not_allowed_names = ['hell', 'shit', 'stupid']      # class attribute
    users_count = 0                                     # class attribute
    
    @classmethod
    def show_users_count(cls):
        print(f'There is/are {cls.users_count} user(s)')
    
    @staticmethod
    def say_hello():
        print('Hello from a static method!')
    
    def __init__(self, first_name, middle_name, last_name, gender):
        self.first_name =   first_name if first_name not in MemberBasic.not_allowed_names else 'NA'
        self.middle_name =  middle_name if middle_name not in MemberBasic.not_allowed_names else 'NA'
        self.last_name =    last_name if last_name not in MemberBasic.not_allowed_names else 'NA'
        self.gender =       gender
        MemberBasic.users_count += 1
    
    def get_full_name(self):
        return f'{self.first_name} {self.middle_name} {self.last_name}'
    
    def get_name_with_title(self):
        if self.gender == 'm':
            return f'Hello Mr. {self.first_name}'
        elif self.gender == 'f':
            return f'Hello Ms./Mrs. {self.first_name}'
        else:
            return f'Hello {self.first_name}'
    
    def get_all_info(self):
        return f'{self.get_name_with_title()}, your full name is {self.get_full_name()}'

# class testing:
print('initial users count= ', MemberBasic.users_count) 
MemberBasic.show_users_count()

member1 = MemberBasic('Amr', 'Wael', 'Gaafer', 'm')
member2 = MemberBasic('Wael', 'Ali', 'Gaafer', 'm')
member3 = MemberBasic('Lina', 'Amr', 'Gaafer', 'f')
member4 = MemberBasic('hell', 'shit', 'stupid', '-')

print('dir(member1)= ', dir(member1))
print('member1.__class__= ', member1.__class__)

print(member1.first_name)
print(member2.first_name)
print(member3.first_name)
print(member4.first_name)

print(member1.get_full_name())          # = print(Member.get_full_name(member1))
print(member1.get_name_with_title())
print(member1.get_all_info())


print('final users count= ', MemberBasic.users_count)
MemberBasic.show_users_count()

print('MmemberBasic class magic methods call:')

print('member1.__str__= ', member1.__str__())
print('member1.__repr__= ', member1.__repr__())
print('member1.__class__= ', member1.__class__)

MemberBasic.say_hello()
print('# --------------------------------------------- #')

class Skill:
    """
    A class with default parameter (no parameters initialization required)
    """
    def __init__(self):
        self.skills = ['PLC', 'C++', 'Python']
    def __str__(self):
        return f'my skills are {self.skills}'
    def __len__(self):
        return len(self.skills)

profile = Skill()
print(profile.__class__)
print(profile)          # reflects __str__ return
print(len(profile))     # reflects __len__ return

profile.skills.append('MySQL')
print(profile)          # reflects __str__ return
print(len(profile))     # reflects __len__ return

# --------------------------------------------------------------------------------------------------
# Methods types (only by convention in Python):
#   getter:     proper way to get the values of the attributes
#   setter:     proper way to set the values of the attributes
# --------------------------------------------------------------------------------------------------

print('\n# ********************************************* #')
print('Getters and Setters:\n')

class MemberMutable:
    def __init__(self, name):
        self._name = name      # non-public attribute (by convention)
    def say_hello(self):
        return f'Hello {self._name}'
    def get_name(self):     # getter member function
        return self._name
    def set_name(self, new_name):
        self._name = new_name


my_member = MemberMutable('Amr')
print(my_member.get_name())
my_member.set_name('Gaafer')
print(my_member.get_name())

# --------------------------------------------------------------------------------------------------
# @property Decorator: transforms a method into a property
# --------------------------------------------------------------------------------------------------

print('\n# ********************************************* #')
print('@property Decorator:\n')

class MemberWithProperty:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def say_hello(self):
        return f'Hello {self.name}'
    @property
    def age_in_days(self):
        return self.age * 365

one = MemberWithProperty('Amr', 35)
print(one.say_hello())
# print(one.age_in_days())  # gives TypeError
print(one.age_in_days)

# --------------------------------------------------------------------------------------------------
# Python crash course
# --------------------------------------------------------------------------------------------------

print('\n# ********************************************* #')
print('Python crash course:\n')

class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.is_open = False
        self._number_served = 0

    def describe_restaurant(self):
        return f'{self.restaurant_name} serves {self.cuisine_type} cuisine.'
    def open_restaurant(self):
        if (self.is_open):
            return f'{self.restaurant_name} is already open!'
        else:
            self.is_open = True
            return f'{self.restaurant_name} is now open.'
    def close_restaurant(self):
        if (not self.is_open):
            return f'{self.restaurant_name} is already closed!'
        else:
            self.is_open = False
            return f'{self.restaurant_name} is now closed!'

    @property
    def number_served(self):
        return self._number_served

    @number_served.setter
    def number_served(self, number_served):
        if number_served < 0:
            raise ValueError('Number served cannot be negative')
        self._number_served = number_served

    def increment_number_served(self, number_increment):
        self.number_served += number_increment

restaurant1= Restaurant('Ahl Cairo', 'Egyptian')
restaurant2 = Restaurant('Sushi World', 'Japanese')
restaurant3 = Restaurant('Pasta House', 'Italian')
print(restaurant1.describe_restaurant())
print(restaurant2.describe_restaurant())
print(restaurant3.describe_restaurant())
print(restaurant1.open_restaurant())
print(restaurant2.open_restaurant())
print(restaurant3.open_restaurant())
print(restaurant1.open_restaurant())
print(f'number of customers initially served = {restaurant1.number_served}')
restaurant1.number_served = 50
print(f'number of customers served = {restaurant1.number_served}')
restaurant1.increment_number_served(10)
print(f'number of customers served before closure = {restaurant1.number_served}')
print(restaurant1.close_restaurant(), '\n')

class User:
    def __init__(self, first_name, last_name, age, job_title, country):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.job_title = job_title
        self.country = country
        self.login_attempts = 0

    def describe_user(self):
        return f'form User class: {self.first_name} {self.last_name} is a {self.age}-year-old {self.job_title} from {self.country}.'
    def greet_user(self):
        return f'Hello {self.first_name} {self.last_name}!'

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0

user1 = User('Amr', 'Gaafer', 38, 'Software Engineer', 'Egypt')
print(user1.describe_user())
print(user1.greet_user())

print(f'number of login attempts initially = {user1.login_attempts}')
user1.increment_login_attempts()
user1.increment_login_attempts()
user1.increment_login_attempts()
print(f'number of login attempts due to password forgotten = {user1.login_attempts}')
user1.reset_login_attempts()
print(f'number of login attempts after successfully loged-in = {user1.login_attempts}')
