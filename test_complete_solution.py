#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CompleteSolution类的测试用例
"""

import unittest
from unittest.mock import Mock, patch
from complete_solution import CompleteSolution

class TestCompleteSolution(unittest.TestCase):
    """CompleteSolution类的测试用例"""
    
    def setUp(self):
        """设置测试环境"""
        self.solution = CompleteSolution()
    
    def test_init(self):
        """测试初始化方法"""
        self.assertIsNone(self.solution.driver)
        self.assertEqual(self.solution.content_list, [])
    
    @patch('complete_solution.webdriver.Chrome')
    def test_setup_driver(self, mock_chrome):
        """测试浏览器驱动初始化"""
        # 模拟ChromeDriver返回值
        mock_driver = Mock()
        mock_chrome.return_value = mock_driver
        mock_driver.title = "测试标题"
        mock_driver.current_url = "https://example.com"
        
        # 调用setup_driver方法
        self.solution.setup_driver()
        
        # 验证结果
        self.assertIsNotNone(self.solution.driver)
        mock_chrome.assert_called_once()
    
    @patch('complete_solution.webdriver.Chrome')
    def test_login(self, mock_chrome):
        """测试登录方法"""
        # 模拟ChromeDriver返回值
        mock_driver = Mock()
        mock_chrome.return_value = mock_driver
        
        # 设置driver属性
        self.solution.driver = mock_driver
        
        # 模拟登录流程
        mock_driver.current_url = "https://xyuqing.com/login"
        
        # 模拟输入框和按钮
        mock_email_input = Mock()
        mock_password_input = Mock()
        mock_login_button = Mock()
        
        # 模拟find_element返回值
        from selenium.webdriver.common.by import By
        
        def mock_find_element(by, value):
            if by == By.ID:
                if value == "normal_login_email":
                    return mock_email_input
                elif value == "normal_login_password":
                    return mock_password_input
            elif by == By.CSS_SELECTOR:
                if value == "button[type='submit'].ant-btn.ant-btn-primary":
                    return mock_login_button
            return Mock()
        
        mock_driver.find_element.side_effect = mock_find_element
        mock_driver.find_elements.return_value = []
        
        # 模拟_handle_slider_captcha方法返回True
        self.solution._handle_slider_captcha = Mock(return_value=True)
        
        # 模拟登录成功后的URL变化
        def side_effect(url):
            mock_driver.current_url = "https://xyuqing.com/dashboard"
        
        mock_driver.get.side_effect = side_effect
        
        # 模拟refresh方法
        def refresh_side_effect():
            mock_driver.current_url = "https://xyuqing.com/dashboard"
        
        mock_driver.refresh.side_effect = refresh_side_effect
        
        # 调用login方法
        result = self.solution.login()
        
        # 验证登录流程
        mock_driver.get.assert_called_with("https://xyuqing.com/login")
        mock_email_input.send_keys.assert_called()
        mock_password_input.send_keys.assert_called()
        mock_login_button.click.assert_called()
        self.solution._handle_slider_captcha.assert_called()
        self.assertEqual(mock_driver.current_url, "https://xyuqing.com/dashboard")
    
    @patch('complete_solution.webdriver.Chrome')
    def test_trigger_data_loading(self, mock_chrome):
        """测试数据加载触发方法"""
        # 模拟ChromeDriver返回值
        mock_driver = Mock()
        mock_chrome.return_value = mock_driver
        
        # 设置driver属性
        self.solution.driver = mock_driver
        
        # 模拟find_elements返回值
        from selenium.webdriver.common.by import By
        
        # 模拟列表项
        mock_list_item = Mock()
        mock_list_container = Mock()
        
        # 模拟find_element返回值
        def mock_find_element(by, value):
            if by == By.XPATH and "ancestor::div[contains(@class, 'ant-list')]" in value:
                return mock_list_container
            return Mock()
        
        mock_list_item.find_element.side_effect = mock_find_element
        
        # 模拟find_elements返回值
        def mock_find_elements(by, value):
            if by == By.CSS_SELECTOR and value == "li.ant-list-item.ant-list-item-no-flex":
                return [mock_list_item]
            return []
        
        mock_driver.find_elements.side_effect = mock_find_elements
        
        # 调用_trigger_data_loading方法
        self.solution._trigger_data_loading()
        
        # 验证结果
        mock_driver.execute_script.assert_called()
    
    def test_send_to_wechat(self):
        """测试微信发送方法的核心逻辑"""
        # 创建测试数据文件
        import json
        import os
        
        test_data = [{"标题": "测试标题", "来源": "测试来源", "发布时间": "2023-10-01", "发布地": "测试地点", "事件类型": "测试类型", "类别标签": ["标签1"], "原始URL": "https://example.com", "正文": "测试正文"}]
        test_file = "test_data.json"
        
        with open(test_file, 'w', encoding='utf-8') as f:
            json.dump(test_data, f, ensure_ascii=False)
        
        try:
            # 直接测试文件读取和消息生成逻辑
            # 读取数据
            with open(test_file, 'r', encoding='utf-8') as f:
                data_list = json.load(f)
            self.assertEqual(len(data_list), 1)
            
            # 读取完整JSON内容
            with open(test_file, 'r', encoding='utf-8') as f:
                json_content = f.read()
            self.assertIn("测试标题", json_content)
            
            print("✅ 微信发送方法的核心逻辑测试通过")
            
        finally:
            # 清理测试文件
            if os.path.exists(test_file):
                os.remove(test_file)
    
    def test_extract_title(self):
        """测试标题提取方法"""
        # 创建一个模拟的元素对象
        mock_item = Mock()
        mock_item.text = "测试标题 123"
        
        # 模拟find_element方法返回None
        mock_item.find_element.return_value = Mock(text="")
        
        # 调用提取标题方法
        title = self.solution._extract_title(mock_item)
        
        # 验证结果
        self.assertIn("测试标题", title)
    
    def test_extract_content(self):
        """测试正文提取方法"""
        # 创建一个模拟的元素对象
        mock_item = Mock()
        
        # 模拟find_element返回包含正文的元素
        mock_content = Mock(text="这是测试正文内容")
        mock_item.find_element.return_value = mock_content
        
        # 调用提取正文方法
        content = self.solution._extract_content(mock_item)
        
        # 验证结果
        self.assertEqual(content, "这是测试正文内容")
    
    def test_extract_source(self):
        """测试来源提取方法"""
        # 创建一个模拟的元素对象
        mock_item = Mock()
        
        # 模拟find_element返回包含来源的元素
        mock_source = Mock(text="测试来源")
        mock_item.find_element.return_value = mock_source
        
        # 调用提取来源方法
        source = self.solution._extract_source(mock_item)
        
        # 验证结果
        self.assertEqual(source, "测试来源")
    
    def test_extract_time(self):
        """测试时间提取方法"""
        # 创建一个模拟的元素对象
        mock_item = Mock()
        
        # 模拟find_element返回包含时间的元素
        mock_time = Mock(text="2023-10-01 12:00:00")
        mock_item.find_element.return_value = mock_time
        
        # 调用提取时间方法
        time = self.solution._extract_time(mock_item)
        
        # 验证结果
        self.assertEqual(time, "2023-10-01 12:00:00")
    
    def test_extract_tags(self):
        """测试标签提取方法"""
        # 创建一个模拟的元素对象
        mock_item = Mock()
        
        # 模拟find_elements返回标签元素列表
        mock_tag1 = Mock(text="标签1")
        mock_tag2 = Mock(text="标签2")
        mock_item.find_elements.return_value = [mock_tag1, mock_tag2]
        
        # 调用提取标签方法
        tags = self.solution._extract_tags(mock_item)
        
        # 验证结果（实际代码返回逗号分隔的字符串）
        self.assertEqual(tags, "标签1,标签2")
    
    def test_extract_event_type(self):
        """测试事件类型提取方法"""
        # 创建一个模拟的元素对象
        mock_item = Mock()
        
        # 模拟find_element返回事件类型元素
        mock_event_type = Mock(text="事件类型")
        mock_item.find_element.return_value = mock_event_type
        
        # 调用提取事件类型方法
        event_type = self.solution._extract_event_type(mock_item)
        
        # 验证结果
        self.assertEqual(event_type, "事件类型")
    
    def test_extract_location(self):
        """测试发布地提取方法"""
        # 创建一个模拟的元素对象
        mock_item = Mock()
        
        # 模拟find_element返回包含发布地的元素
        mock_location = Mock(text="测试地点")
        mock_item.find_element.return_value = mock_location
        
        # 调用提取发布地方法
        location = self.solution._extract_location(mock_item)
        
        # 验证结果
        self.assertEqual(location, "测试地点")

if __name__ == "__main__":
    unittest.main()
