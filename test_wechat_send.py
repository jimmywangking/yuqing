[
  {
    "标题": "测试标题1",
    "来源": "测试来源1",
    "发布时间": "2023-10-01",
    "发布地": "测试地点1",
    "事件类型": "测试类型1",
    "类别标签": "标签1",
    "原始URL": "https://example.com/1",
    "正文": "测试正文1"
  },
  {
    "标题": "测试标题2",
    "来源": "测试来源2",
    "发布时间": "2023-10-02",
    "发布地": "测试地点2",
    "事件类型": "测试类型2",
    "类别标签": "标签2",
    "原始URL": "https://example.com/2",
    "正文": "测试正文2"
  }
]
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信发送功能的专门测试类
"""

import unittest
from unittest.mock import Mock, patch
import os
import tempfile
import json

class TestWeChatSend(unittest.TestCase):
    """微信发送功能测试类"""
    
    def setUp(self):
        """设置测试环境"""
        self.test_data = [
            {"标题": "测试标题1", "来源": "测试来源1", "发布时间": "2023-10-01", "发布地": "测试地点1", "事件类型": "测试类型1", "类别标签": "标签1", "原始URL": "https://example.com/1", "正文": "测试正文1"},
            {"标题": "测试标题2", "来源": "测试来源2", "发布时间": "2023-10-02", "发布地": "测试地点2", "事件类型": "测试类型2", "类别标签": "标签2", "原始URL": "https://example.com/2", "正文": "测试正文2"}
        ]
        
    def test_macos_wechat_open(self):
        """测试macOS微信打开命令"""
        print("\n🔍 测试macOS微信打开命令...")
        
        # 测试open命令
        result = os.system("open -Ra WeChat")
        self.assertEqual(result, 0, "❌ WeChat应用不存在")
        print("✅ WeChat应用存在于系统中")
        
        # 测试open命令是否能启动微信
        print("📱 尝试启动微信...")
        result = os.system("open -g -a WeChat")  # -g表示不激活窗口
        self.assertEqual(result, 0, "❌ 无法启动微信")
        print("✅ 微信启动命令执行成功")
    
    def test_pyautogui_import(self):
        """测试pyautogui导入"""
        print("\n🔍 测试pyautogui导入...")
        try:
            import pyautogui
            import pyperclip
            print("✅ pyautogui和pyperclip导入成功")
        except ImportError as e:
            self.fail(f"❌ 无法导入必要库: {e}")
    
    def test_screen_size(self):
        """测试屏幕尺寸获取"""
        print("\n🔍 测试屏幕尺寸获取...")
        try:
            import pyautogui
            screen_width, screen_height = pyautogui.size()
            print(f"✅ 屏幕尺寸: {screen_width}x{screen_height}")
            self.assertGreater(screen_width, 0, "❌ 屏幕宽度无效")
            self.assertGreater(screen_height, 0, "❌ 屏幕高度无效")
            
            # 检查是否为15寸MacBook Pro
            if screen_width == 1440 and screen_height == 900:
                print("📱 检测到15寸MacBook Pro (1440x900分辨率)")
            elif screen_width == 2880 and screen_height == 1800:
                print("📱 检测到15寸MacBook Pro (2880x1800分辨率，Retina屏)")
            else:
                print(f"📱 检测到其他屏幕分辨率")
                
        except Exception as e:
            self.fail(f"❌ 无法获取屏幕尺寸: {e}")
    
    def test_json_file_creation(self):
        """测试JSON文件创建"""
        print("\n🔍 测试JSON文件创建...")
        
        # 创建临时文件
        with tempfile.NamedTemporaryFile(suffix='.json', delete=False) as f:
            temp_filename = f.name
        
        try:
            # 写入测试数据
            with open(temp_filename, 'w', encoding='utf-8') as f:
                json.dump(self.test_data, f, ensure_ascii=False, indent=2)
            
            # 验证文件内容
            with open(temp_filename, 'r', encoding='utf-8') as f:
                loaded_data = json.load(f)
            
            self.assertEqual(loaded_data, self.test_data, "❌ JSON文件内容不匹配")
            print(f"✅ JSON文件创建成功: {temp_filename}")
            print(f"   文件大小: {os.path.getsize(temp_filename)} 字节")
            
        finally:
            # 清理临时文件
            if os.path.exists(temp_filename):
                os.remove(temp_filename)
                print(f"✅ 临时文件已清理: {temp_filename}")
    
    def test_clipboard_operations(self):
        """测试剪贴板操作"""
        print("\n🔍 测试剪贴板操作...")
        
        try:
            import pyperclip
            
            # 测试复制
            test_text = "测试剪贴板内容"
            pyperclip.copy(test_text)
            
            # 测试粘贴
            clipboard_content = pyperclip.paste()
            self.assertEqual(clipboard_content, test_text, "❌ 剪贴板操作失败")
            print(f"✅ 剪贴板操作成功: '{clipboard_content}'")
            
        except Exception as e:
            self.fail(f"❌ 剪贴板操作失败: {e}")
    
    def test_wechat_search_coordinates(self):
        """测试微信搜索相关坐标"""
        print("\n🔍 测试微信搜索相关坐标...")
        
        try:
            import pyautogui
            
            # 获取屏幕尺寸
            screen_width, screen_height = pyautogui.size()
            
            # 计算搜索相关坐标
            search_box_x = screen_width // 2
            search_box_y = 25
            result_x = screen_width // 4
            result_y = 150
            
            print(f"✅ 屏幕尺寸: {screen_width}x{screen_height}")
            print(f"✅ 搜索框坐标: ({search_box_x}, {search_box_y})")
            print(f"✅ 搜索结果坐标: ({result_x}, {result_y})")
            
            # 验证坐标有效性
            self.assertGreaterEqual(search_box_x, 0, "❌ 搜索框X坐标无效")
            self.assertGreaterEqual(search_box_y, 0, "❌ 搜索框Y坐标无效")
            self.assertGreaterEqual(result_x, 0, "❌ 搜索结果X坐标无效")
            self.assertGreaterEqual(result_y, 0, "❌ 搜索结果Y坐标无效")
            
        except Exception as e:
            self.fail(f"❌ 坐标计算失败: {e}")

if __name__ == "__main__":
    print("============================================================")
    print("    微信发送功能测试 v1.0    ")
    print("============================================================")
    unittest.main(verbosity=2)
