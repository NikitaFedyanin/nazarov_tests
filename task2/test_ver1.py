from selenium import webdriver
from Pages.button_int_quota_page import ButtonIntQuota
from Pages.main_page import MainPage
from  Pages.API import API
import unittest

browser = webdriver.Chrome()
url = 'http://127.0.0.1:8080/'
class TestQuots(unittest.TestCase):
    def setUp(self):
        self.main_page = MainPage(browser)
        self.button_qota = ButtonIntQuota(browser)
        self.api = API()
        browser.get(url)
    def test1(self):

        self.main_page.int_quota_button_and_click()
        self.button_qota.entering_into_a_line_name('A')
        self.button_qota.entering_into_a_line_value(10)
        self.button_qota.button_save_click()
        self.main_page.page_refreshes()
        """Проверки"""
        self.main_page.checks_the_name("A")
        self.main_page.checks_the_value("A",10)
        self.api.delete_quota("A")

    def test2(self):
        self.api.creating_quot({"id": None,"name": "A","type": 1,"int_value": "10"})
        self.main_page.page_refreshes()
        self.main_page.num_quota_and_click("A").click()
        self.button_qota.clear_input_name()
        self.button_qota.clear_input_value()
        self.button_qota.entering_into_a_line_name('B')
        self.button_qota.entering_into_a_line_value(120)
        self.button_qota.button_save_click()
        self.main_page.page_refreshes()
        """Проверки"""
        self.main_page.checks_the_name("B")
        self.main_page.checks_the_value('B',120)
        self.api.delete_quota('B')

    def test3(self):
        self.api.creating_quot({"id": None, "name": "B", "type": 1, "int_value": "120"})
        self.main_page.page_refreshes()
        self.main_page.click_button_del("B")
        self.main_page.alert()
        self.main_page.page_refreshes()
        """Проверкаа"""
        self.main_page.cecking_del_quot('B')
