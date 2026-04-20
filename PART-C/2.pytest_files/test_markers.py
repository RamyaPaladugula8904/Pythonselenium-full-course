
#markers: to group the test cases we use the concept markers
#to execute specific test_function we give marker
#types of markers:- 2 types

'''
1.inbuilt marker:-

   thise are already pre-defined marker
   in inbuilt again 4 types:-

   1.skip
   2.skipif
   3.parametrize
   4.xfail


2.custom markers:-
 customer marker are user defined
'''

#syntax of markers:-

'''@pytest.mark.markername
   def test_function():
       pass '''

#-------------------------------------------------------------------------------------------------

#2.custom markers:-


import pytest
'''
def test_login():
    print("login executing")

@pytest.mark.sanity
def test_reg():
    print("register executing")'''


#to excute type the below command in terminal
# py -m pytest test_markers.py -vs -m="sanity"

#output:-

'''
2 collected
1 selected
'''
#-------------------------------------------------------------------------------------------
'''
def test_login():
    print("login executing")

@pytest.mark.sanity
def test_reg():
    print("register executing")    #only this one selected

def test_logout():
    print("logout executing")

def test_sigin():
    print("signin executing")'''


#output:-
'''
4 items collected
1 selected
3 dislected'''
#--------------------------------------------------------------------------------------------

#important note:-

#working:-
#which ever test_function is marked with mark only that function will selected
#which ever test_function is not marked with marker those are disselected

#---------------------------------------------------------------------------------------------------
'''
@pytest.mark.sanity
def test_login():
    print("login executing")

@pytest.mark.sanity
def test_reg():
    print("register executing")

def test_logout():
    print("logout executing")

@pytest.mark.sanity
def test_sigin():
    print("signin executing")'''

#output:-

'''
4 collected
3 selected
1 diselect'''

#------------------------------------------------------------------------------------------

'''
@pytest.mark.sanity
def test_login():
    print("login executing")

@pytest.mark.sanity
def test_reg():
    print("register executing")

@pytest.mark.sanity
def test_logout():
    print("logout executing")

@pytest.mark.sanity
def test_sigin():
    print("signin executing")'''

#output

'''
all 4 collected
all 4 selected'''

#----------------------------------------------------------------------------------------

'''
@pytest.mark.sanity
def test_login():
    print("login executing")


def test_reg():
    print("register executing")

@pytest.mark.sanity
def test_logout():
    print("logout executing")


def test_sigin():
    print("signin executing")'''



# pytest test_marker.py -vs  <-----(normal command)

#if i pass the above condition in terminal what is the output

#output:-
'''
all 4 executed '''

#-------------------------------------------------------------------------------------------------------------------------

#difference between commend:-
'''
# pytest test_marker.py -vs ---------------->everything get executed

#pytest test_marker.py -vs -m="sanity" --------->execute test_function which are marked with sanity marker
'''
#---------------------------------------------------------------------------------------------------------------------
#execute only regression in this code:
'''
@pytest.mark.sanity
def test_login():
    print("login executing")


def test_reg():
    print("register executing")

@pytest.mark.regression
def test_logout():
    print("logout executing")'''

#to execute regression pass this command in terminal
# same command in place of sanity write regression

# py -m pytest test_marker.py -vs ------------------------> all executed
# py -m pytest test_marker.py -vs -m="regression" -------->logout executed
# py -m pytest test_marker.py -vs -m="sanity" ------------->login executed

#------------------------------------------------------------------------------------------
'''
@pytest.mark.sanity
def test_login():
    print("login executing")


def test_reg():
    print("register executing")


@pytest.mark.sanity
@pytest.mark.regression
def test_logout():         #both the commands will accept for this logout
    print("logout executing")'''

#output:-

#py -m pytest test_marker.py -vs -m="sanity"    ----->test_login,test_logout
# py -m pytest test_marker.py -vs -m="regression" ---->test_logout
# py -m pytest test_marker.py -vs --------------------->all selected

#----------------------------------------------------------------------------------------------------------------
'''
@pytest.mark.sanity
def test_login():
    print("login executing")


def test_reg():
    print("register executing")


@pytest.mark.sanity
@pytest.mark.regression
def test_logout():
    print("logout executing")

@pytest.mark.sanity
@pytest.mark.smoke
def test_signin():
    print("signin executing")'''

#py -m pytest test_marker.py -vs -m="sanity" -------------->login,logout,signin
#py -m pytest test_marker.py -vs -m="smoke"-----------------> signin executed

#---------------------------------------------------------------------------------------------------------------

'''
@pytest.mark.regression
@pytest.mark.sanity
def test_login():
    print("login executing")


@pytest.mark.smoke
def test_reg():
    print("register executing")


@pytest.mark.sanity
@pytest.mark.regression
def test_logout():
    print("logout executing")

@pytest.mark.sanity
@pytest.mark.smoke
def test_signin():
    print("signin executing")'''

#output:-

#py -m pytest test_marker.py -vs -m="sanity and smoke" -------------->signin get executed
#py -m pytest test_marker.py -vs -m="regression and smoke"------------> 0 selected because combination both markers not there in code
#py -m pytest test_marker.py -vs -m="regression and sanity"--------------> login,logout executed

#OR means anything one condition shold satisfy then it is true

#py -m pytest test_marker.py -vs -m="sanity or smoke"--------------> 4 executed, login,register,logout,signin
#py -m pytest test_marker.py -vs -m="regression or sanity"--------->3 executed , login,logout,signin
#py -m pytest test_marker.py -vs -m="regression or smoke"-----------> all 4 executed


#py -m pytest test_marker.py -vs -m="sanity"-------------------------> login,logout,signin get executed
#py -m pytest test_marker.py -vs -m="regression"---------------------->login,logout
#py -m pytest test_marker.py -vs -m="smoke"-------------------------->register,signin

#########################################################################################################################################################



#1.inbuilt markers:-

#1.skip marker:-

# to skip the execution of testcases we use skip marker
#it will skip the testcases which are decorated with @pytest.mark.skip

#syntax:-
'''@pytest.mark.skip
   def test_function():
       pass'''

#command:-

#py -m pytest test_markers.py -m="skip"


#example:-
'''
def test_login():
    print("login executing")

@pytest.mark.skip
def test_reg():             #this one get skipped
    print("register executing")


def test_logout():
    print("logout executing")


def test_sigin():
    print("signin executing")'''

#-----------------------------------------------------------------------------------------------

'''
def test_login():
    print("login executing")

@pytest.mark.skip
def test_reg():                     #this one get skipped
    print("register executing")

@pytest.mark.skip
def test_logout():                #this one get skipped
    print("logout executing")


def test_sigin():
    print("signin executing")'''

#--------------------------------------------------------------------------------------
'''
@pytest.mark.skip
class TestSample:
    def test_login(self):
        print("login executing")


    def test_reg(self):
        print("register executing")


    def test_logout(self):
        print("logout executing")


    def test_sigin(self):
        print("signin executing")
'''

#output:-

#entire marker get skip
#--------------------------------------------------------------------------------------

'''
class TestSample:
    def test_login(self):
        print("login executing")

    @pytest.mark.skip
    def test_reg(self):
        print("register executing")


    def test_logout(self):
        print("logout executing")


    def test_sigin(self):
        print("signin executing")
'''
#output:-

#only register will skip

#-----------------------------------------------------------------------------------------------------------------
############################################################################################################################

#2.skipif marker:-

#this also used to skip the execution  of the test_cases or test_functions
#but the skip is based on condition
# it take 2 arguments
'''
1st argument is ----> condition
2nd argument -------> reason'''

#both are manditory arguments

#syntax:-
'''@pytest.mark.skipif(condition,reason)
    def test_function():
        pass'''

#note:-

#when condition is True, it skip the execution of testcase
#if condition is False ,it will execute the testcase
##note:- if the condition is not given by default the condition will be consider as True and it will skipp the execution when the condition is not given
##note: it will through error because reason is manditaroy argument

#------------------------------------------------------------------------------------------------------------------------------------------------------------------
#example-1:-

'''
@pytest.mark.skipif(False,reason="login already done")
def test_login():
    print("login execution")'''


#output:- condition is false.so it is executed
'''
collected 1 item                                                        

test_markers.py::test_login login execution
PASSED'''

#--------------------------------------------------------------

#example-2:-
'''
@pytest.mark.skipif(True,reason="login already done")
def test_login():
    print("login execution")'''


#output:-

'''
collected 1 item                                                        
test_markers.py::test_login SKIPPED (login already done)'''

#---------------------------------------------------------------------------------------------

#example-3:-

#if both the values are negavtive skip?
'''
a=int(input("enter the value for a: "))
b=int(input("enter the value for b: "))
@pytest.mark.skipif(a<0 and b<0 ,reason="the values are not positive")
def test_login():
    print("login execution")'''

#output:-

'''collecting ... enter the value for a: -9
enter the value for b: -8
collected 1 item                                                        

test_markers.py::test_login SKIPPED (the values are not positive)'''

#-----------------------------------------------------------------------------------------------------

#example-4:-
#note:- if the condition is not given by default the condition will be consider as True and it will skipp the execution when the condition is not given

'''
@pytest.mark.skipif(reason="login already done")
def test_login():
    print("login execution")'''

#-------------------------------------------------------------------------------------------------------------

#note: it will through error because reason is manditaroy argument

'''
@pytest.mark.skipif(False)
def test_login():
    print("login execution")'''

#output:-
'''it is an error reason should be manditory '''

#-------------------------------------------------------------------------------------------------------------------------
'''
@pytest.markskipif(True,reason="execution done")
class TestSample:
    def test_func(sel):
        print("function executing")
        
    def test_login(self):
        pt("login executing")'''

#note:- skip will applied for all the test_function


#########################################################################################################################

#3.Xfail marker:-

#xfail means expected failure
#xfail = “I know this test will fail, don’t treat it as a problem.”

#It is used when you know a test will fail due to a bug or incomplete feature,
# but you don’t want it to be counted as a failure

#syntax:-
''' @pytest.mark.xfail
     def test_function():
        pass'''

#we are expecting the test function to fail
#if the testcase failed, then we will get output xfail
#if the testcase passed, then we will get output xpass
'''
def test_login():      #normal function without xfail i wrote 
    print("login executing")'''   #output passed

'''
def test_login():
    pt("login executing") '''   #output :- failed


#error in the code means xfail as output otherwise xpass as output

'''   
@pytest.mark.xfail
def test_login():
    print("login executing") '''   #output as xpass


'''
@pytest.mark.xfail
def test_login():
    pt("login executing")  '''  #output as xfail

'''
@pytest.mark.xfail
def test_sigin():
    print("signin executing") '''  #xpass


'''
@pytest.mark.xfail
def test_sigin():
    raise exception '''    #xfail as output

'''
@pytest.mark.xfail
def test_login():
    print("login executing")      #xpass

def test_sample():
    a=25
    assert a%2==0,'not even'  #assertion error: not even (if condition is fall)
    print("even")             #failed

def test_logout():
    pt("logout executing")    # failed


@pytest.mark.xfail
def test_signin():
    pt("sigin executing")    #xfail'''



'''
@pytest.mark.xfail
class TestSample:
    def test_login(self):
        print("login executing")      #xpass

    def test_sample(self):
        a=25
        assert a%2==0,'not even'  #assertion error: not even (if condition is fall)
        print("even")             #xfail

    def test_logout(self):
        pt("logout executing")    # xfail



    def test_signin(self):
        pt("sigin executing")    #xfail'''

#-------------------------------------------------------------------------------------------------------
##################################################################################################################


#3.parametrize marker:-

#it used to run the same test function with multiple sets of input
#inseted of creating function again and again.we use parametarize marker
#we create only one test_function


#syntax:

''' @pytest.mark.parametrize("variable1,variable2",[(value1,value2)]'''
#each varaiable should be seperated by comma


'''
#in this example:-
#i have A 30 values,B 30 values so that i have to create 30 functions to add 30 values
#this  is not a good thing
#so to avoid that we use parametarize marker

# def test_data():
#     a=20
#     b=20
#     print(a+b)
# 
# def test_add1():
#     a=10
#     b=90
#     print(a+b)
# 
# def test_add2():
#     a=70
#     b=20
#     print(a+b)
 '''



#syntax:

''' @pytest.mark.parametrize("variable1,variable2",[(value1,value2)]'''

'''
@pytest.mark.parametrize("a,b",[(20,10),(10,90),(70,20),(20,26)])
def test_add(a,b):  #created 1 test_function
    print(a+b)'''


#output:-
'''
collecting ... collected 4 items

PART-C/2.pytest_files/test_markers.py::test_add[20-10] 
PART-C/2.pytest_files/test_markers.py::test_add[10-90] 
PART-C/2.pytest_files/test_markers.py::test_add[70-20] 
PART-C/2.pytest_files/test_markers.py::test_add[20-26] 

============================== 4 passed in 0.05s ==============================
PASSED            [ 25%]30
PASSED            [ 50%]100
PASSED            [ 75%]90
PASSED            [100%]46
'''

#real time example:-

'''
from selenium import webdriver
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()

@pytest.mark.parametrize("username,password",[("ramya","123456"),("arbin","123456"),("surya","98765"),("sravani","12345")])
def test_saucedemo(username,password):
    driver.get("https://www.saucedemo.com/")
    sleep(3)
    driver.find_element("id","user-name").send_keys(username)
    driver.find_element("id", "password").send_keys(password)
    driver.find_element("id", "login-button").click()
    sleep(4)

'''

'''
from selenium import webdriver
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()

@pytest.mark.parametrize("username,password",[("ramya","123456"),("arbin","123456"),("surya","98765"),("sravani","12345")])
def test_instagram(username,password):
    driver.get("https://www.instagram.com/?hl=en")
    sleep(3)
    driver.find_element("name","email").send_keys(username)
    driver.find_element("name", "pass").send_keys(password)
    driver.find_element("xpath", "//div[@role='none']").click()
    sleep(4)
'''

#--------------------------------------------------------------------------------------------------------------------------------------
####################################################################################################################################################







