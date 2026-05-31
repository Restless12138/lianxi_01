from page.page_login import PageLogin
from script import log
from tools import DriverTools


class TestLogin:

    def setup_method(self):
        """前置方法"""
        # 准备数据
        driver = DriverTools.get_driver()
        self.page_login = PageLogin(driver)
        # 调用方法
        self.page_login.open_url()

    def teardown_method(self):
        """后置方法"""
        DriverTools.quit_driver()

    def test_01_login_success(self):
        # 准备数据
        # 调用方法
        self.page_login.login("student", "Password123")
        # 打印日志
        result = self.page_login.get_success_result()
        # print(f"登录结果:{result}")
        log.info(f"登录结果:{result}")
        # 断言
        assert "Success" in result

    def test_02_login_fail_name_error(self):
        # 准备数据
        # 调用方法
        self.page_login.login("sssss", "Password123")
        # 打印日志
        result = self.page_login.get_fail_result()
        # print(f"登录结果:{result}")
        log.info(f"登录结果:{result}")
        # 断言
        assert "username is invalid" in result

    def test_02_login_fail_pwd_error(self):
        # 准备数据
        # 调用方法
        self.page_login.login("student", "Prd123")
        # 打印日志
        result = self.page_login.get_fail_result()
        # print(f"登录结果:{result}")
        log.info(f"登录结果:{result}")
        # 断言
        assert "password is invalid" in result
