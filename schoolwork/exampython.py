import math 
import random

def ex1():
    print("what is your name and what is your favourite color ? ")
    name = input("my name is ")
    the_color = input("my favourite is ")
    print(f"welcome {name}, we very happy to see you here")


def ex2():
    weight = int(input("answer your weight in pound : "))
    pound_to_kilo = 0.4536
    print(f"your weight in kilograms is {weight*pound_to_kilo}")


def ex3()   :
    number = [5,2,5,2,2]
    for i in (number) :
        print(f"{i*"x"}")


def ex4():
    number = [5,2,5,2,2]
    for i in (number):
        output = ""
        for j in range (i):
            output += "x"
        print(output)


def ex5() :
    number = [1, 2 , 5 , 7,3]
    x = max(number)
    print (x)


def ex6(*number) :
    number_set = []
    for i in number :
        if i not in number_set :
            number_set.append(i)       
    print(number_set)


def ex7():
    number = [1 , 2 , 4 , 5 , 6 , 1 , 2]

    infor = int(input("enter a number here : "))

    while infor > len(number) :
        print("the number is too big !!")
        infor = int(input("enter the number again : "))

    larber  = {
        "0" : "zero",
        "1" : "one",
        "2" : "two",
        "3" : "three",
        "4" : "four",
        "5" : "five",
        "6" : "six",
        "7" : "seven",
        "8" : "eight",
        "9" : "nine"
    }

    no_mem = "no member found"
    for i in range(infor):
        print(larber.get(str(i),no_mem),end = " ")  


def ex8():
    class Person:
        def __init__(self, name, age):
            self.name = name
            self.age = age
        def talk(self):
            print(f"my name is {self.name}")


def ex9() :
    
    pass
