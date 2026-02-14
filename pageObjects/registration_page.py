from pageObjects.Login_page import login_page_class
from selenium.webdriver.common.by import By

class registration_page_class(login_page_class):
    Name_xpath = "//input[@id='name']"
    confirm_password_xpath = "//input[@id='password-confirm']"


    def name_enter(self,name):
        self.driver.find_element(By.XPATH,self.Name_xpath).send_keys(name)

    def confirm_password_enter(self,confirm_password):
        self.driver.find_element(By.XPATH,self.confirm_password_xpath).send_keys(confirm_password)


