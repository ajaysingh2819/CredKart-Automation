from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait






class login_page_class:

    email_box_id = "email"
    password_box_id = "password"
    login_xpath = "//button[@type='submit']"
    menu_box_xpath = "//a[@role='button']"
    logout_button_xpath = "//a[normalize-space()='Logout']"


    def __init__(self,driver):
        self.driver = driver



    def Enter_email(self,email):
        self.driver.find_element(By.ID,self.email_box_id).send_keys(email)

    def Enter_password(self,password):
        self.driver.find_element(By.ID,self.password_box_id).send_keys(password)

    def login_and_register__button(self):
        self.driver.find_element(By.XPATH,self.login_xpath).click()

    def Click_menu_button(self):
        self.driver.find_element(By.XPATH,self.menu_box_xpath).click()

    def logout_button(self):
        self.driver.find_element(By.XPATH,self.logout_button_xpath).click()

    def verify_menu_button_visibility(self):
        try:
            wait = WebDriverWait(self.driver,5)
            wait.until(expected_conditions.visibility_of_element_located((By.XPATH,self.menu_box_xpath)))
            self.driver.find_element(By.XPATH,self.menu_box_xpath)
            return "pass"
        except:
            return "fail"





