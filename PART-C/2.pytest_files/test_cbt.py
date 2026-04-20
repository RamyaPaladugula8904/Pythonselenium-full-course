#cross brower testing:-
#same script testing in different browser


from selenium import webdriver
from time import sleep
import pytest


@pytest.fixture(scope='class',params=[1,2,3,'hi']) #how many values i pass in params that many times execution will happen             #scope apply for individual class
def setup(request):
    request.param                             #request.param will fetch the current value of param
    a = request.param                        #if my script is executing 2nd time.then request.param return 2
    if a==1:                                 #if (param) a==1 it execute in chrome browser
        driver=webdriver.Chrome()
    elif a==2:                              #if execution happend 2nd time means.open in edge
        driver=webdriver.Edge()
    elif a==3:
        driver=webdriver.Firefox()


    driver.get("https://demowebshop.tricentis.com/")
    sleep(5)
    yield driver               #return driver
    driver.close()    #post task (teardown)


class TestRegister:
    def test_register_link(self,setup):                        #we pass only fixture as argument it is a rule ;here setup is a fixture
        setup.find_element("link text", "Register").click()    #setup = driver
        sleep(2)

    def test_gender(self,setup):
        setup.find_element("id","gender-female").click()
        sleep(2)

    def test_Fname(self,setup):
        setup.find_element("id","FirstName").send_keys("ramya")
        sleep(2)

    def test_Lname(self,setup):
        setup.find_element("id","LastName").send_keys("paladugula")
        sleep(2)

    def test_email(self, setup):
        setup.find_element("id", "Email").send_keys("ramya@gmail.com")
        sleep(2)

    def test_password(self, setup):
        setup.find_element("id", "Password").send_keys("1234567890")
        sleep(2)

    def test_cpassword(self, setup):
        setup.find_element("id", "ConfirmPassword").send_keys("1234567890")
        sleep(2)


    def test_register_button(self, setup):
        setup.find_element("id", "register-button").click()
        sleep(2)


class TestLogin:
    def test_login_link(self,setup):
        setup.find_element("link text","Log in").click()
        sleep(2)

    def test_email(self,setup):
        setup.find_element("id","Email").send_keys("ramya@gmail.com")
        sleep(2)

    def test_password(self, setup):
        setup.find_element("id", "Password").send_keys("1234567890")
        sleep(2)

    def test_RememberMe(self, setup):
        setup.find_element("id", "RememberMe").click()
        sleep(2)


    def test_login_button(self, setup):
        setup.find_element("xpath", "//input[@value='Log in']").click()
        sleep(2)

