#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信发送功能的详细调试脚本
包含屏幕截图和精确坐标定位
"""

import os
import json
import time
import pyautogui
import pyperclip
from datetime import datetime

# 保存截图的目录
screenshot_dir = "wechat_screenshots"
if not os.path.exists(screenshot_dir):
    os.makedirs(screenshot_dir)

def take_screenshot(step):
    """拍摄屏幕截图"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{screenshot_dir}/screenshot_{step}_{timestamp}.png"
    pyautogui.screenshot(filename)
    print(f"   📸 截图已保存: {filename}")
    return filename

def test_wechat_send_debug(group_name="thinker"):
    """详细调试微信发送功能"""
    print("============================================================")
    print("    微信发送功能详细调试脚本    ")
    print("===========================================================")
    
    # 1. 创建模拟数据
    print("\n📝 创建模拟数据...")
    mock_data = [
        {"标题": "测试标题1", "来源": "测试来源1", "发布时间": "2023-10-01", "发布地": "测试地点1", "事件类型": "测试类型1", "类别标签": "标签1", "原始URL": "https://example.com/1", "正文": "测试正文1"},
        {"标题": "测试标题2", "来源": "测试来源2", "发布时间": "2023-10-02", "发布地": "测试地点2", "事件类型": "测试类型2", "类别标签": "标签2", "原始URL": "https://example.com/2", "正文": "测试正文2"}
    ]
    print(f"✅ 模拟数据创建成功，共 {len(mock_data)} 条")
    
    # 2. 导出数据为JSON文件
    print("\n📝 导出数据为JSON文件...")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"test_data_{timestamp}.json"
    
    try:
        json_data = json.dumps(mock_data, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"❌ JSON序列化失败: {e}")
        return False
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(json_data)
    print(f"✅ 数据已导出到文件: {filename}")
    print(f"   文件大小: {os.path.getsize(filename)} 字节")
    
    # 3. 发送到微信群聊
    print(f"\n📱 准备发送到微信群聊 '{group_name}'...")
    
    # 确保pyautogui的设置正确
    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = 1  # 设置操作间的延迟
    
    # 获取屏幕尺寸
    screen_width, screen_height = pyautogui.size()
    print(f"   屏幕尺寸: {screen_width}x{screen_height}")
    take_screenshot("0_initial")
    
    # 步骤1：在macOS系统内打开微信app
    print("\n1. 在macOS系统内打开微信app...")
    
    # 使用open命令打开微信
    print("   使用open命令打开微信...")
    result = os.system("open -a WeChat")
    if result == 0:
        print("   ✅ 微信启动命令执行成功")
        time.sleep(5)  # 增加等待时间，确保微信完全打开
        take_screenshot("1_wechat_opened")
    else:
        print(f"   ❌ 微信启动命令执行失败，错误码: {result}")
        return False
    
    print("✅ 微信app已成功打开")
    
    # 步骤2：使用快捷键打开微信搜索
    print(f"\n2. 使用快捷键打开微信搜索...")
    
    # 确保微信窗口在最前面
    print("   激活微信窗口...")
    # 使用Command+Tab切换到微信
    pyautogui.hotkey('command', 'tab')
    time.sleep(2)
    take_screenshot("2_wechat_activated")
    
    # 使用微信内置的搜索快捷键Command+F
    print("   使用微信内置搜索快捷键Command+F...")
    pyautogui.hotkey('command', 'f')
    time.sleep(2)
    take_screenshot("3_search_opened")
    
    # 3. 输入群聊名称
    print(f"   输入群聊名称 '{group_name}'...")
    
    # 先清空搜索框
    pyautogui.hotkey('command', 'a')
    pyautogui.press('backspace')
    time.sleep(0.5)
    
    # 直接输入群聊名称，避免剪贴板问题
    print(f"   直接输入群聊名称 '{group_name}'...")
    pyautogui.typewrite(group_name)
    time.sleep(3)  # 等待搜索结果出现
    take_screenshot("4_group_searched")
    
    # 4. 选择搜索结果
    print("\n4. 选择搜索结果...")
    
    # 使用方向键选择第一条结果
    print("   使用方向键选择第一条结果...")
    pyautogui.press('down')  # 向下箭头选择第一条结果
    time.sleep(1)
    take_screenshot("5_result_selected")
    
    # 按Enter键进入群聊
    print("   按Enter键进入群聊...")
    pyautogui.press('enter')
    time.sleep(3)  # 等待群聊窗口打开
    take_screenshot("6_chat_opened")
    
    # 步骤5：在聊天窗口内输入导出的json文件的内容
    print("\n5. 在聊天窗口内输入导出的json文件的内容...")
    
    # 读取json文件内容
    with open(filename, 'r', encoding='utf-8') as f:
        json_content = f.read()
    
    # 复制到剪贴板
    print(f"   准备发送的JSON数据大小: {len(json_content)} 字符")
    pyperclip.copy(json_content)
    print("   ✅ JSON数据已复制到剪贴板")
    
    # 粘贴到微信聊天窗口
    print("   粘贴JSON内容...")
    pyautogui.hotkey('command', 'v')
    time.sleep(3)  # 等待内容粘贴完成
    take_screenshot("7_content_pasted")
    
    # 步骤6：发送消息
    print("\n6. 发送消息...")
    pyautogui.press('enter')
    time.sleep(3)  # 等待消息发送完成
    take_screenshot("8_message_sent")
    
    print(f"\n✅ 数据已成功发送到微信群聊 '{group_name}'")
    print(f"✅ 测试完成！")
    print(f"📸 所有截图已保存到目录: {screenshot_dir}")
    
    # 清理测试文件
    if os.path.exists(filename):
        os.remove(filename)
        print(f"✅ 测试文件已清理: {filename}")
    
    return True

if __name__ == "__main__":
    test_wechat_send_debug()
