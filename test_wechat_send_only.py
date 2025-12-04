#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信发送功能的独立测试脚本
使用模拟数据，不依赖于登录流程
"""

import os
import json
import time
import pyautogui
import pyperclip
from datetime import datetime

def test_wechat_send(group_name="thinker"):
    """测试微信发送功能"""
    print("============================================================")
    print("    微信发送功能独立测试    ")
    print("============================================================")
    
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
    
    # 步骤1：在macOS系统内打开微信app
    print("\n1. 在macOS系统内打开微信app...")
    
    # 使用open命令打开微信
    print("   使用open命令打开微信...")
    result = os.system("open -a WeChat")
    if result == 0:
        print("   ✅ 微信启动命令执行成功")
        time.sleep(5)  # 增加等待时间，确保微信完全打开
    else:
        print(f"   ❌ 微信启动命令执行失败，错误码: {result}")
        return False
    
    print("✅ 微信app已成功打开")
    
    # 步骤2：在微信的搜索框内搜索对应的群聊名称
    print(f"\n2. 在微信的搜索框内搜索群聊 '{group_name}'...")
    
    # 1. 确保微信窗口在最前面
    print("   激活微信窗口...")
    # 使用屏幕中心位置激活微信窗口
    center_x = screen_width // 2
    center_y = screen_height // 2
    pyautogui.click(center_x, center_y)  # 点击屏幕中心，激活微信窗口
    time.sleep(2)
    
    # 2. 点击微信窗口顶部的搜索图标/搜索框
    print("   点击微信搜索框...")
    search_box_x = screen_width // 2
    search_box_y = 25
    print(f"   搜索框坐标: ({search_box_x}, {search_box_y})")
    pyautogui.click(search_box_x, search_box_y)  # 点击屏幕顶部中央
    time.sleep(2)
    
    # 3. 输入群聊名称
    print(f"   输入群聊名称 '{group_name}'...")
    # 先清空搜索框
    pyautogui.hotkey('command', 'a')
    pyautogui.press('backspace')
    time.sleep(0.5)
    
    # 输入群聊名称
    pyperclip.copy(group_name)
    pyautogui.hotkey('command', 'v')
    print(f"   ✅ 已输入群聊名称 '{group_name}'")
    time.sleep(3)  # 等待搜索结果出现
    
    # 步骤3：在搜索结果里点击第一条群聊记录
    print("\n3. 在搜索结果里点击第一条群聊记录...")
    
    # 点击搜索结果的第一条
    result_x = screen_width // 4
    result_y = 150
    print(f"   搜索结果坐标: ({result_x}, {result_y})")
    pyautogui.click(result_x, result_y)  # 点击搜索结果位置
    time.sleep(3)  # 等待群聊窗口打开
    
    # 步骤4：在聊天窗口内输入导出的json文件的内容
    print("\n4. 在聊天窗口内输入导出的json文件的内容...")
    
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
    
    # 步骤5：发送消息
    print("\n5. 发送消息...")
    pyautogui.press('enter')
    time.sleep(3)  # 等待消息发送完成
    
    print(f"\n✅ 数据已成功发送到微信群聊 '{group_name}'")
    print(f"✅ 测试完成！")
    
    # 清理测试文件
    if os.path.exists(filename):
        os.remove(filename)
        print(f"✅ 测试文件已清理: {filename}")
    
    return True

if __name__ == "__main__":
    test_wechat_send()
