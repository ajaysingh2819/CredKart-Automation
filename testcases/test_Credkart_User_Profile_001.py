import time

import pytest
from pageObjects.Login_page import login_page_class
from pageObjects.add_to_cart import add_to_cart
from pageObjects.registration_page import registration_page_class


from utilities.ReadProperties import ReadConfigClass
from utilities.logger import log_generator_class
from utilities.XL_utilities import excel_methods
import allure
from faker import Faker
@pytest.mark.usefixtures("browser_setup")
class Test_User_Profile:
    driver = None
    file_path = r"D:\credence\New Microsoft Excel Worksheet.xlsx"
    sheet_name = "Sheet1"
    login_url = ReadConfigClass.get_login_url_data()
    log = log_generator_class.log_gen_method()
    row_count = excel_methods.count_rows(file_path,sheet_name)
    registration_url = ReadConfigClass.get_registration_url_data()
    add_to_cart_url = ReadConfigClass.get_cred_kart_url()


    def test_credkart_login(self):

        for i in range(2,self.row_count+1):
            self.driver.get(self.login_url)
            self.lp = login_page_class(self.driver)

            email = excel_methods.read_data_from_excel(self.file_path,self.sheet_name,i,2)
            password = excel_methods.read_data_from_excel(self.file_path,self.sheet_name,i,3)
            expected_result = excel_methods.read_data_from_excel(self.file_path,self.sheet_name,i,4)
            self.log.info("Testcase verify login has started")


            self.log.info(f"opening browser and getting{self.login_url}")
            self.log.info("opened login page and entering email")
            self.lp.Enter_email(email)
            self.log.info("enter password")
            self.lp.Enter_password(password)
            self.log.info("clicking login button")
            self.lp.login_and_register__button()
            self.log.info("verifying menu button ")
            if  self.lp.verify_menu_button_visibility() == "pass":
                self.log.info("clicking menu button")
                self.lp.Click_menu_button()
                self.log.info("clicking logout button")
                self.lp.logout_button()
                excel_methods.write_data_to_excel(self.file_path,self.sheet_name,i,5,"login pass")
                time.sleep(2)
            else:
                excel_methods.write_data_to_excel(self.file_path, self.sheet_name, i, 5, "login fail")




    @pytest.mark.sanity
    def test_Credkart_registration(self):
        fake = Faker()
        self.driver.get(self.registration_url)
        self.rp = registration_page_class(self.driver)
        self.rp.name_enter(fake.user_name())
        self.rp.Enter_email(fake.free_email())
        self.rp.Enter_password("credence@123")
        self.rp.confirm_password_enter("credence@123")
        self.rp.login_and_register__button()
        time.sleep(2)
        if self.rp.verify_menu_button_visibility():
            return "pass"
        else:
            return "fail"
    @pytest.mark.regression
    def test_add_to_cart(self):

        email = "Credencetest@test.com"
        password = "Credence@123"
        self.driver.get(self.add_to_cart_url)
        self.ad = add_to_cart(self.driver)
        self.ad.login_button()

        self.ad.Enter_email(email)
        self.ad.Enter_password(password)

        self.ad.login_and_register__button()




        self.ad.click_on_laptop()
        self.ad.click_on_add_to_cart()
        time.sleep(2)
        self.ad.select_quantity(1,3)
        self.ad.click_on_continue_shopping()
        self.ad.click_on_xbox()
        self.ad.click_on_add_to_cart()
        time.sleep(2)
        self.ad.select_quantity(2, 4)
        self.ad.click_on_continue_shopping()
        self.ad.click_on_electric_guitar()
        self.ad.click_on_add_to_cart()
        time.sleep(2)
        self.ad.select_quantity(3, 2)
        time.sleep(2)
        self.ad.click_on_proceed_to_checkout()
        if self.ad.check_out_text() == "Checkout form":
            return "pass"
        else:
            return "fail"

























