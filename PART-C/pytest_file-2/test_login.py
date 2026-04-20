
from time import sleep
import pytest

@pytest.mark.order(2)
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



#command to run the code in terminal
#py -m pytest -vs