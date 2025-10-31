from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from time import sleep
class ChinaMoocPage():
    def __init__(self,driver):
        self.driver=driver
    def click_element(self,locator: tuple):#tuple包含定位方法和定位表达式
        "鼠标点击"
        element = self.driver.find_element(*locator)
        element.click()
    def hover_and_click(self, hover_locator: tuple, click_locator: tuple):#同上
        """鼠标悬停然后点击延伸出的元素"""
        hover_element = self.driver.find_element(*hover_locator)
        ActionChains(self.driver).move_to_element(hover_element).perform()
        sleep(2)  # 等待悬停效果出现
        click_element = self.driver.find_element(*click_locator)
        click_element.click()