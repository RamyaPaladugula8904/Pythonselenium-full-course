#last concept in pytest

#dependencies:-
#One test depends on another test’s result
#we can create dependency between test cases
#one test case can be depend on other test case

#to use this concept 1st install dependency
#go to terminal
'''pip install pytest-dependency'''
#if it is not working go to python packages in search box enter
'''pytest-dependency'''


#example:-
#take 2 pages register and login
#login page depend on register page
#without registering we cannot login

#syntax:-
'''
@pytest.mark.dependency()    #independent testcase(does not dependent on any test case)
def test_func1():
    pass


@pytest.mark.dependency(depends=['test_func1'])   #test_func2 is dependent on test_func1
def test_func2():
    pass
    
'''

#points to remember:-
'''
1.if the independent testcase execute without any error,then dependent test case also executes without any error
2.if the independent testcase itselef not working fine or getting error then the dependent test case will skipped

'''

import pytest
import pytest_dependency

'''
@pytest.mark.dependency()
def test_sample():           #independent
    pu("sample executing")   #print is incorrect so it will not execute.it is failed.


@pytest.mark.dependency(depends=['test_sample'])
def test_random():   #dependent
    print("sample random")
'''

#output:-
'''
collected 2 items                                           

test_dependencies.py::test_sample FAILED
test_dependencies.py::test_random SKIPPED (test_r...)'''

#-----------------------------------------------------------------------
'''
@pytest.mark.dependency()
def test_sample():           #independent
    print("sample executing")
    

@pytest.mark.dependency(depends=['test_sample'])
def test_random():   #dependent
    print("sample random")'''

#independent is working fine so dependent also work
#both pass

#--------------------------------------------------------------------------

'''
@pytest.mark.dependency()
def test_sample():         # independent
    print("sample executing")

def test_login():
    print("login executing")

@pytest.mark.dependency(depends=['test_sample'])
def test_random():
    print("sample random")'''

#output:
'''
collected 3 items                                           

test_dependencies.py::test_sample sample executing
PASSED
test_dependencies.py::test_login login executing
PASSED
test_dependencies.py::test_random sample random
PASSED
'''

#-----------------------------------------------------------------------------
'''
@pytest.mark.dependency()
class TestSample:
    def test_sample(self):  # independent
        print("sample executing")

    @pytest.mark.dependency(depends=['test_sample'])
    def test_sample2(self):  # dependent
        print("sample executing")
'''
#output:-
'''
collected 2 items                                           

test_dependencies.py::TestSample::test_sample sample executin
g
PASSED
test_dependencies.py::TestSample::test_random SKIPPED
'''
#------------------------------------------------------------------------------------

'''class TestSample:
   @pytest.mark.dependency()
   def test_sample(self):
       print("sample executing")


class TestSample2:
   @pytest.mark.dependency(depends=['test_sample'])   
   def test_sample2(self):
       print("sample executing")
'''


# collected 2 items
#
# test_dependencies.py::TestSample::test_sample sample executing
# PASSED
# test_dependencies.py::TestSample2::test_sample2 SKIPPED (test_sample2 depends on test_sample2)
#----------------------------------------------------------------------------------------------------
#above code work cheyali aante use this syntax:-
'''e code work avvali aante sntax change cheyali '''
#e syntax use cheyali
'''@pytest.mark.dependency=['class name::funcname']'''
#-----------------------------------------------------------------------------------------

#same code it is working now
#inside the class lo kuda dependency work cheyali aante
#syntax iidi use cheyali
#'''@pytest.mark.dependency=['class name::funcname']'''

'''
class TestSample:
   @pytest.mark.dependency()
   def test_sample(self):
       print("sample executing")


class TestSample2:
   @pytest.mark.dependency(depends=['TestSample::test_sample'])
   def test_sample2(self):
       print("sample executing")
'''
# collected 2 items
#
# test_dependencies.py::TestSample::test_sample sample executing
# PASSED
# test_dependencies.py::TestSample2::test_sample2 sample executing
# PASSED
#------------------------------------------------------------------------------------

#pytest will look for test_sample in the global area(outside the class)
#so we don't have test_sample in the global area
#since our testcase(random test_function) dependent on test_sample but test_sample not present in global area
#in such situation it will skip executing test_random
#
'''
class TestSample:
    @pytest.mark.dependency()
    def test_sample(self):  # independent
        print("sample executing")

    @pytest.mark.dependency(depends=['test_sample'])
    def test_random(self): #dependent
        print("sample random")'''

#--------------------------------------------------------------------------------
'''
@pytest.mark.dependency()
def test_sample():    # independent
    print("sample executing")
    
class TestSample:
    @pytest.mark.dependency(depends=['test_sample'])
    def test_random(self):    # dependent
        print("sample random")'''

#output:- both pass
#
# collected 2 items
#
# test_dependencies.py::test_sample sample executing
# PASSED
# test_dependencies.py::TestSample::test_random random executing
# PASSED

#------------------------------------------------------------------------
'''
@pytest.mark.dependency()
def test_sample():  # independent
    raise Exception


class TestSample:
    @pytest.mark.dependency(depends=['test_sample'])
    def test_random(self):  # dependent
        print("sample random")'''

#output:-fail,skipped
#raise exeception means fail.if it fail random also fail

#
# collected 2 items
#
# test_dependencies.py::test_sample FAILED
# test_dependencies.py::TestSample::test_random SKIPPED (test_random depends on test_sample)


#------------------------------------------------------------------------

#if we want to make pytest to check inside the class then use below syntax:
#syntax:
'''@pytest.mark.dependency=['clas name::funcname']'''

'''
class TestSample:
    @pytest.mark.dependency()
    def test_sample(self):  # independent
        print("sample executing")

    @pytest.mark.dependency(depends=['TestSample::test_sample'])
    def test_random(self): #dependent
        print("sample random")'''

#output:-
# collected 2 items
#
# test_dependencies.py::TestSample::test_sample sample executing
# PASSED
# test_dependencies.py::TestSample::test_random random executing
# PASSED
