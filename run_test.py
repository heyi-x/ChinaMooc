import unittest
import time
from htmltestreport import HTMLTestReport

test_dir= './testCase'
suites=unittest.defaultTestLoader.discover(test_dir,pattern='test*.py')
if __name__ =='__main__':
    now_time=time.strftime("%Y-%m-%d %H_%M_%S")
    report_path='./report/report'+now_time+'.html'
    report=HTMLTestReport(report_path,title='测试报告',description='v1.0')
    report.run(suites)