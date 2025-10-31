import sys
import unittest
from selenium import webdriver
sys.path.append('D:\\rjzdh\\ChinaMooc')
from time import sleep
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from page.ChinaMooc_page_sector import ChinaMoocPage
class TestChinamooc(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Edge()
        cls.base_url = 'https://www.icourse163.org'
        cls.driver.maximize_window()
        cls.driver.get(cls.base_url)
        cls.sector = ChinaMoocPage(cls.driver)
        sleep(2)
        cls.original_window = cls.driver.current_window_handle
    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
    def setUp(self):
        """每个测试用例前确保回到初始窗口"""
        # 关闭所有非初始窗口
        for window_handle in self.driver.window_handles:
            if window_handle != self.original_window:
                self.driver.switch_to.window(window_handle)
                self.driver.close()
        # 切换回初始窗口
        self.driver.switch_to.window(self.original_window)
        # 刷新页面确保状态重置
        self.driver.get(self.base_url)
        sleep(2)
    def test_ChinaMooc_sector_case1(self):
        """测试点击计算机板块"""
        computer_locator = (By.XPATH, '//*[@id="app"]/div/div/div[1]/div[1]/div[5]/span[1]/a')
        self.sector.click_element(computer_locator)
        sleep(2)
        #切换新窗口
        for window_handle in self.driver.window_handles:
            if window_handle != self.original_window:
                self.driver.switch_to.window(window_handle)
                break
        sleep(2)
        title = self.driver.title
        self.assertEqual(title,"计算机_中国大学MOOC(慕课)")
        self.driver.close()
    def test_ChinaMooc_sector_case2(self):
        """测试点击'期末突击'板块"""
        Assault_locator = (By.XPATH, '//*[@id="app"]/div/div/div[1]/div[1]/div[4]/span[1]/a')
        self.sector.click_element(Assault_locator)
        sleep(2)
        #切换新窗口
        for window_handle in self.driver.window_handles:
            if window_handle != self.original_window:
                self.driver.switch_to.window(window_handle)
                break
        sleep(2)
        title = self.driver.title
        self.assertEqual(title,"期末突击_中国大学MOOC(慕课)")
    def test_ChinaMooc_sector_case3(self):
        """测试鼠标悬停再点击'教育教学板块'"""
        # 先悬停在课程上
        hover_locator = (By.CSS_SELECTOR, '#web-nav-container > div > div > div > div._25Ri6 > div > div:nth-child(1) > span')
        # 然后点击出现的"教育教学"选项
        click_locator = (By.CSS_SELECTOR, '#web-nav-container > div > div > div > div._25Ri6 > div > div:nth-child(1) > div > div > div._1I0rS > div:nth-child(4) > div:nth-child(12) > p')
        self.sector.hover_and_click(hover_locator, click_locator)
        sleep(2)
        # 切换新窗口
        for window_handle in self.driver.window_handles:
            if window_handle != self.original_window:
                self.driver.switch_to.window(window_handle)
                break
        sleep(2)
        title = self.driver.title
        self.assertEqual(title,"教育教学_中国大学MOOC(慕课)")
if __name__=='__main__':
    unittest.main(verbosity=2)