from selenium.webdriver.common.by import By
import re
class ChinaMoocPage():
    def __init__(self,driver):
        self.driver=driver
    def search(self,keyword):
        "执行搜索"
        search_input=self.driver.find_element(By.XPATH,'//*[@id="web-nav-container"]/div/div/div/div[3]/div[1]/div[1]/div[1]/span/input')
        search_input.clear()
        search_input.send_keys(keyword)
        self.driver.find_element(By.XPATH,'//*[@id="web-nav-container"]/div/div/div/div[3]/div[1]/div[1]/div[1]/span/span/span[2]').click()
    def get_results_count(self):
        """使用正则表达式从页面源码中提取搜索结果数量"""
        try:
            element = self.driver.find_element(By.XPATH, '//*[@id="searchResult"]/div/div[2]/div[1]')
            text = element.text
            # 使用正则提取括号中的数字
            match = re.search(r'\((\d+)\)', text)
            return int(match.group(1)) if match else 0
        except Exception as e:
            print(f"获取课程数量出错: {str(e)}")
            return 0
    def is_no_result(self):
        """检查是否显示无结果提示"""
        try:
            no_result = self.driver.find_element(By.XPATH, '//div[contains(@class, "ant-empty-description")]//span[contains(., "暂无")]')
            return no_result.is_displayed()
        except Exception as e:
            print(f"检查无结果时出错：{str(e)}")
            return False
    def get_page_title(self):
        """获取页面标题"""
        return self.driver.title
    def get_search_results_text(self):
        """获取所有搜索结果的文本内容"""
        try:
            results = self.driver.find_elements(By.XPATH, '//*[@id="searchResult"]/div/div[3]/div[1]/div/div[1]/div[2]/div[2]/div[1]/div[2]/div[1]')
            return " ".join([result.text for result in results])
        except:
            return ""