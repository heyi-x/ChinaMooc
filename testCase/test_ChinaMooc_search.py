import sys
import unittest
from selenium import webdriver
sys.path.append('D:\\rjzdh\\ChinaMooc')
from time import sleep
from page.ChinaMooc_page_search import ChinaMoocPage
class TestChinamooc(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Edge()
        cls.base_url = 'https://www.icourse163.org'
        cls.driver.maximize_window()
        cls.driver.get(cls.base_url)
        sleep(2)
    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
    def setUp(self):
        self.search_page=ChinaMoocPage(self.driver)
        self.driver.get(self.base_url)
    def test_ChinaMooc_search_case1(self):
        """测试搜索高等数学"""
        self.search_page.search("高等数学")
        sleep(2)
        count = self.search_page.get_results_count()
        print(f"提取到的课程数量: {count}")
        self.assertGreater(count, 0, "高等数学课程数量应该大于0")
        self.assertIn("高等数学",self.search_page.get_search_results_text(), "结果中应包含关键词")
    def test_ChinaMooc_search_case2(self):
        """测试搜索英语@#"""
        self.search_page.search("英语@#")
        sleep(2)
        count = self.search_page.get_results_count()
        print(f"提取到的课程数量: {count}")
        self.assertGreater(count, 0, "英语@#课程数量应该大于0")
    def test_ChinaMooc_search_case3(self):
        """测试搜索无效关键词"""
        keyword="abcdefg123"
        self.search_page.search(keyword)
        sleep(2)
        self.assertTrue(self.search_page.is_no_result(),"搜索无效关键词应暂无相关内容")
        self.assertEqual(self.search_page.get_results_count(),0,"搜索无效关键词应返回0个结果")
if __name__=='__main__':
    unittest.main(verbosity=2)