import pytest

from page.page_login import PageLogin
from script import log
from tools import DriverTools, read_json


class TestLogin:

    def setup_method(self):
        """前置"""
        # 准备
        driver = DriverTools.get_driver()
        self.page_login = PageLogin(driver)
        # 调用方法
        self.page_login.open_url()

    def teardown_method(self):
        """后置"""
        DriverTools.quit_driver()

    @pytest.mark.parametrize("username, password, expect", read_json("login_data.json"))
    def test_01_login(self, username, password, expect):
        # 准备数据
        try:
            # 调用方法
            self.page_login.login(username, password)
            # 获取结果
            if expect == "Success":
                result = self.page_login.get_success_result()
            else:
                result = self.page_login.get_fail_result()
            # 打印日志
            log.debug(f"登录结果: {result} | 期望值: {expect}")
            # 断言
            assert expect in result
        except Exception as e:
            log.error(f"测试执行过程中发生异常: {e}")
            raise

