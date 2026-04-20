#create one directory
#inside that create 3 files
'''
1.conftest :- e name a ivvalli conftest
2.test_login :- this 2 we can give what ever we want
3.test_reg
'''


#conftest.py:-
#it is a file we keep fixtures that can be used by all the test files
#conftest.py automatically recognizes all the testfiles and fixture will be applied to all the test files present inside that particular folder
#the file name should must be conftest.py


from selenium import webdriver
from time import sleep
import pytest

@pytest.fixture(scope='class')
def setup():   #fixture
    driver=webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")
    sleep(2)        #pre task launching browser
    yield driver
    driver.close()  #post task closing
