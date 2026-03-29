a_number = 1
a_string = "some string"

#cac thu vien trong python co the them vao qua cau truc import <liberlary>
import math
#math hay ten thu vien se duoc coi la 1 dang doi tuong 
#string trong python co dang index dac biet index se tao vong dam bao luon lay duoc du lieu trong string
#vd: a_string[-1] = "g"
#string co the dung chuoi index de in ra vd: a_string[0:3] = "som"

#dau \ dung de bieu dien 1 so ky tu dac biet

#co the cau truc lai du lieu thong qua ham dac biet f"{ }"
# f"{2+2} {la bon}.." thi ket qua la "4 la bon" cac du lieu trong ngoac se duoc thu hien truoc khi chuyen ve dang string

#cac dang du lieu trong python deu la cac doi tuong chung co cac ham chuc nang rieng co the duoc goi qua cu phap du_lieu.method 
#cac chuc nang nay se khong lam thay doi truc tiep su lieu goc

def vd1 () :
    print(a_string.upper())
    print(a_string)

#pyton co 3 dang du lieu so la nguyen, thuc, so phuc
#so phuc co dang x = a+bj (j thay cho i trong thuc te)
#ta van co the su dung cac loai toan tu dac biet nhu +=,-=...
#co 3 dang toan tu so sanh chinh and, or, not.

def vd2 ():
    if 1 > 3 :
        print("you are dump")
    elif 1 < 2 :
        print("you look normal")
    if 0 < a_number < 2 :
        print ("it still work")
    # vong lap trong python for, while ,for...else,
    for i in range(1,10,2):
        print(i)
    else:
        print("this is a new function")
    condition = True
    for i in range(5):
        print("it will be break")
        if condition:
            break
    else:
        print("this is a new function")
#for ... else thi for chay nhu thuong con else chi chay khi for khong bi ngat

command = ""
#while command != "stop":
#   command = input("write some thing: ")

# ham trong python co cau truc sau:  def <function_name>(<prameters>):
# co 2 loai ham chinh 1 cai lam cac nhiem vu (no tra ve none) 1 cai tra ve 1 gia tri nao do qua return

def inra(a_name):
    print(a_name)

def taora(a_name):
    return f"toi ten {a_name}"

my_name = "tuan"
#inra(my_name)
#print(taora(my_name))

#khi goi ham thi phai cho day du cac tham so (prameters)
#neu muon goi ham ma khong can dua tham so vao thi ta can tao gia tri cho tham chieu
def inra2(a_name = "tuan"):
    print(a_name)

#inra2()

# khi su dung ham thi tham so co the la 1 *arg (co the coi la 1 con tro) thay the cho 1 mang
def multi(*numbers):
    print(numbers)

#multi(2,3,4,5)

# ham tren se cho ra chinh xac nhu sau (2, 3, 4, 5) no khong that su la 1 mang do ta khong the them phan tu

# *arg co coi nhu mang nen co the su dung trong vong lap
# def multi(*numbers):
#       sum = 0
#       for number in numbers:
#               sum += number
#       return sum
# khi goi ham tren va them 1 chuoi cac so vao ta se duoc ket qua cua tong cac so do 

# khi muon import 1 file vao file thi co the import file do vao thong qua phuong thuc sau
# import <file_name>
# neu muon import 1 phan cua file de de dang thao tac thi ta co the lam nhu sau
# from <file_name> import <a_part>

# sau khi import i file thi ta co the thao tac len cac thanh phan cua file do nhu cac ham co san trong cac thu vien
# vd :  x.a()

# phuong thuc lam viec voi file va dia chi la su dung pathlib voi path
# phuong thuc import la from pathlib import Path
# co hai loai la Absolute path va Relative path
# phuong thuc voi Absolute path la Path("directory")

# class trong python 
# phong thuc khai bao la: class <class_name> :
# trong class co cac phuong thuc la cac ham , cac thanh phan la cac bien,
# phuong thuc khai bao 1 phuong thuc la : def <meth_name> ():
# vd def met (self) : 
# phuong thuc khai bao 1 bien la : <opject_name> .var . cac bien nay co the duoc khai bao o bat ky dau trong ham sau khi da khoi tao class
# neu muon khai bao cac thanh phan trong than cua class (contructors) thi khai bao nhu sau  def __init__ (self, var , ...)
# vd
class apairofnumber :
    def __init__(self,var1 = 0 ,var2 = 0) : 
        self.var1 = var1
        self.var2 = var2
        pass
    def inra_var1 (self) : 
        print(f"{self.var1}")
        pass

    def inra_var2 (self) :
        print( f"{self.var2}" )
        pass

        
    
    
pair1 = apairofnumber(0,0)

pair1.var1 = 1
pair1.var2 = 2
pair1.inra_var1
pair1.inra_var2

    # def swappp (self, apairofnumber x ) :

# các contructor la cac doi tuog dua tren cac class lam mau, cac contructor la rieng biet nhung co the tuong tac lan nhau thong qua cac meth cua class hoac qua cac ham 
# vd
pair2  = apairofnumber(0,0) 
# pair2 co the tuong tac voi pair1 thong qua cac meth cua class a