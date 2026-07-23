from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from task2.Pages.base_page import BasePage


class MainPage(BasePage):
    selector_button = (By.ID, "create-integer")
    selector_class_quot = (By.CLASS_NAME, 'mb-4.object-item')
    selector_button_del = (By.CLASS_NAME, 'bi.bi-x-lg')
    selector_list_quot = (By.CLASS_NAME, 'mb-4.object-item')


    def int_quota_button_and_click(self, ):
        """Находит и кликает на кнопку создания квоты"""
        self.find(self.selector_button).click()

    def num_quota_and_click(self, name: str):
        """Кликает на элемент списка квот"""
        list_quot = self.finds(self.selector_list_quot)
        quota = None
        for i in list_quot:
            if name in (i.text).split(' '):
                quota = i
        return quota

    def click_button_del(self, name: str):
        """Находит и кликает на кнопку удаления квоты"""
        actioncains = ActionChains(self.browser)
        list_quots = self.finds(self.selector_list_quot)
        el = None
        for i in list_quots:
            if name in (i.text).split(' '):
                el = i
        but_del = el.find_element(*self.selector_button_del)
        actioncains.move_to_element(el).perform()
        actioncains.move_to_element(but_del).click().perform()

    def alert(self):
        "Закрывает алерт"
        self.alert = self.browser.switch_to.alert
        self.alert.accept()

    def checks_the_name(self, check: str):
        """Проверяет совпадает-ли имя """
        list_qout = self.finds(self.selector_list_quot)
        flag = False
        for i in list_qout:
            if check in (i.text).split(' '):
                flag = True
        assert flag == True

    def checks_the_value(self, name:str, check: int):
        """Проверяет совпадает-ли значение """
        list_qout = self.finds(self.selector_list_quot)
        flag = False
        for i in list_qout:
            if name in (i.text).split(' '):
                if check == int((i.text).split(' ')[-1]):
                    flag = True
        assert flag == True



    def cecking_del_quot(self,name:str):
        """Проверяет удалена-ли квота"""
        flag = False
        list_quots =self.finds(self.selector_list_quot)
        for i in list_quots:
            if name  not in (i.text).split(' '):
                flag = True
        assert flag == True

    def page_refreshes(self):
        """Обновляет страницу"""
        self.browser.refresh()
