
#if we want to controll order of execution then we have to install a plugin or package
#called pytest-order

#to install this plugin type the below command in terminal
#pip install pytest-order

#syntax:-
#@pytest.mark.order(order_number)


from time import sleep
import pytest

@pytest.mark.order(1)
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

