from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.select import Select

from pageObjects.Login_page import login_page_class


class add_to_cart(login_page_class):
    playstation_4 = "//h3[normalize-space()='Playstation 4']"
    Xbox_1 = "//h3[normalize-space()='Xbox One']"
    mac_book = "//h3[normalize-space()='Apple Macbook Pro']"
    apple_ipad = "//h3[normalize-space()='Apple iPad Retina']"
    acoustic_guitar = "//h3[normalize-space()='Acoustic Guitar']"
    electric_guitar = "//h3[normalize-space()='Electric Guitar']"
    headphones = "//h3[normalize-space()='Headphones']"
    speakers = "//h3[normalize-space()='Speakers']"
    add_to_cart_xpath = "//input[@value='Add to Cart']"
    continue_shopping = "//a[@class='btn btn-primary btn-lg']"
    proceed_to_checkout = "//a[@class='btn btn-success btn-lg']"
    check_out_text_xpath = "//h1[normalize-space()='Checkout form']"
    login_button_xpath = "//a[normalize-space()='Login']"


    def click_on_laptop(self):
        self.driver.find_element(By.XPATH,self.playstation_4).click()

    def click_on_xbox(self):
        self.driver.find_element(By.XPATH,self.Xbox_1).click()

    def click_on_macbook(self):
        self.driver.find_element(By.XPATH,self.mac_book).click()

    def click_on_apple_ipad(self):
        self.driver.find_element(By.XPATH,self.apple_ipad).click()

    def click_on_acoustic_guitar(self):
        self.driver.find_element(By.XPATH,self.acoustic_guitar).click()

    def click_on_electric_guitar(self):
        self.driver.find_element(By.XPATH,self.electric_guitar).click()

    def click_on_headphones(self):
        self.driver.find_element(By.XPATH,self.headphones).click()

    def click_on_speakers(self):
        self.driver.find_element(By.XPATH,self.speakers).click()

    def click_on_add_to_cart(self):
        self.driver.find_element(By.XPATH,self.add_to_cart_xpath).click()

    def click_on_continue_shopping(self):
        self.driver.find_element(By.XPATH,self.continue_shopping).click()

    def click_on_proceed_to_checkout(self):
        self.driver.find_element(By.XPATH,self.proceed_to_checkout).click()

    def select_quantity(self,n,quantity):
        select_quantity = f"/html[1]/body[1]/div[1]/table[1]/tbody[1]/tr[{n}]/td[3]/select[1]"
        ad = Select(self.driver.find_element(By.XPATH,select_quantity))
        ad.select_by_visible_text(str(quantity))



    def check_out_text(self):
        check_text = self.driver.find_element(By.XPATH,self.check_out_text_xpath)
        return check_text.text

    def login_button(self):
        self.driver.find_element(By.XPATH,self.login_button_xpath).click()








