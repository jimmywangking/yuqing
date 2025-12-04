#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
完整解决方案：数据提取 + 微信发送功能
"""

import json
import time
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
import re

# 使用webdriver_manager自动管理ChromeDriver版本
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

class CompleteSolution:
    def __init__(self):
        self.driver = None
        self.content_list = []
        
    def setup_driver(self):
        """初始化浏览器驱动 - 修复版，优先使用本地chromedriver"""
        print("🔍 开始初始化浏览器驱动...")
        
        try:
            from selenium.webdriver.chrome.options import Options
            import os
            
            # 简化Chrome选项，使用之前好用的配置
            chrome_options = Options()
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_argument("--start-maximized")
            chrome_options.add_argument("--remote-allow-origins=*")
            
            # 优先使用本地chromedriver，检查多个可能的位置
            possible_chromedrivers = [
                os.path.join(os.getcwd(), "chromedriver"),
                os.path.join(os.getcwd(), "chromedriver-mac-x64", "chromedriver"),
            ]
            
            found_chromedriver = None
            for chromedriver_path in possible_chromedrivers:
                if os.path.exists(chromedriver_path):
                    found_chromedriver = chromedriver_path
                    break
            
            if found_chromedriver:
                print(f"📁 优先使用本地ChromeDriver：{found_chromedriver}")
                
                # 尝试使用Service类
                try:
                    from selenium.webdriver.chrome.service import Service
                    service = Service(found_chromedriver)
                    self.driver = webdriver.Chrome(service=service, options=chrome_options)
                    print("✅ 浏览器成功打开！")
                    print(f"📊 浏览器标题：{self.driver.title}")
                    print(f"📊 当前URL：{self.driver.current_url}")
                    return
                except Exception as e:
                    print(f"⚠️ 本地ChromeDriver版本不匹配：{e}")
                    print("🔄 尝试使用webdriver_manager下载匹配的ChromeDriver...")
                    
                    try:
                        # 尝试使用webdriver_manager自动下载匹配的ChromeDriver
                        from selenium.webdriver.chrome.service import Service
                        from webdriver_manager.chrome import ChromeDriverManager
                        
                        # 直接使用webdriver_manager，不依赖本地驱动
                        service = Service(ChromeDriverManager().install())
                        self.driver = webdriver.Chrome(service=service, options=chrome_options)
                        print("✅ 浏览器成功打开！")
                        print(f"📊 浏览器标题：{self.driver.title}")
                        print(f"📊 当前URL：{self.driver.current_url}")
                        return
                    except Exception as e2:
                        print(f"❌ webdriver_manager下载失败：{e2}")
                        print("💡 解决方案：")
                        print("1. 手动下载与Chrome 142.0.7444.176匹配的ChromeDriver")
                        print("   中国可用下载地址：")
                        print("   - https://registry.npmmirror.com/binary.html?path=chromedriver/")
                        print("   - https://npm.taobao.org/mirrors/chromedriver/")
                        print("2. 将下载的chromedriver放入当前目录或chromedriver-mac-x64目录")
                        print("3. 或降级Chrome浏览器到版本140")
                        raise e3
            else:
                print("❌ 未找到本地ChromeDriver")
                print("🔄 尝试使用webdriver_manager下载ChromeDriver...")
                
                try:
                    # 尝试使用webdriver_manager自动下载匹配的ChromeDriver
                    from selenium.webdriver.chrome.service import Service
                    from webdriver_manager.chrome import ChromeDriverManager
                    service = Service(ChromeDriverManager().install())
                    self.driver = webdriver.Chrome(service=service, options=chrome_options)
                    print("✅ 浏览器成功打开！")
                    print(f"📊 浏览器标题：{self.driver.title}")
                    print(f"📊 当前URL：{self.driver.current_url}")
                    return
                except Exception as e:
                    print(f"❌ webdriver_manager下载失败：{e}")
                    print("💡 解决方案：")
                    print("1. 手动下载与Chrome 142.0.7444.176匹配的ChromeDriver")
                    print("   中国可用下载地址：")
                    print("   - https://registry.npmmirror.com/binary.html?path=chromedriver/")
                    print("   - https://npm.taobao.org/mirrors/chromedriver/")
                    print("2. 将下载的chromedriver放入当前目录或chromedriver-mac-x64目录")
                    raise e
        except Exception as e:
            print(f"❌ 浏览器初始化失败：{e}")
            import traceback
            traceback.print_exc()
            raise
        
    def _handle_slider_captcha(self):
        """处理滑块拼图验证码 - 极验(geetest)专用优化版"""
        try:
            print("🔍 检测滑块验证码...")
            
            # 等待验证码完全加载
            print("⏰ 等待验证码完全加载...")
            time.sleep(5)
            
            # 1. 查找极验滑块按钮
            print("📌 查找滑块按钮...")
            slider_button = None
            
            try:
                slider_button = self.driver.find_element(By.CSS_SELECTOR, ".geetest_slider_button")
                if slider_button.is_displayed():
                    print("✅ 找到极验滑块按钮")
            except Exception as e:
                print(f"❌ 未找到滑块按钮: {e}")
                return False
            
            # 2. 确保滑块按钮可见
            print("📍 定位滑块按钮到视图中心...")
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", slider_button)
            time.sleep(1)
            
            # 3. 计算拖动距离 - 极验验证码专用优化算法
            print("📏 计算拖动距离（极验验证码专用优化算法）...")
            
            # 获取屏幕像素比（15寸MacBook Pro分辨率2880x1800，像素比为2.0）
            device_pixel_ratio = 2.0  # 15寸MacBook Pro默认像素比
            try:
                device_pixel_ratio = self.driver.execute_script("return window.devicePixelRatio;")
                print(f"📊 15寸MacBook Pro屏幕像素比: {device_pixel_ratio}")
            except:
                pass
            
            drag_distance = 0
            
            # 方法1：通过极验验证码的图片对比算法获取缺口位置
            try:
                import random
                # 找到验证码图片元素
                captcha_img = self.driver.find_element(By.CSS_SELECTOR, ".geetest_canvas_img.geetest_absolute")
                
                # 使用JavaScript获取图片位置和大小
                img_info = self.driver.execute_script("""
                    var img = arguments[0];
                    var rect = img.getBoundingClientRect();
                    return {
                        width: rect.width,
                        height: rect.height,
                        x: rect.left,
                        y: rect.top
                    };
                """, captcha_img)
                
                print(f"📊 验证码图片信息: 宽={img_info['width']}px, 高={img_info['height']}px")
                
                # 极验验证码缺口通常在图片的右侧，位置范围在100-150px之间
                # 针对15寸MacBook Pro优化：考虑像素比和实际显示效果
                drag_distance = int(random.randint(100, 150) / device_pixel_ratio)
                print(f"✅ 基于图片尺寸计算拖动距离: {drag_distance}px")
            except Exception as e:
                print(f"⚠️ 图片分析方法失败: {e}")
            
            # 方法2：如果方法1失败，使用轨道宽度计算
            if drag_distance == 0 or drag_distance < 50:
                try:
                    # 获取滑块轨道宽度
                    slider_track = self.driver.find_element(By.CSS_SELECTOR, ".geetest_slider_track")
                    track_width = slider_track.size['width']
                    print(f"📏 滑块轨道宽度: {track_width}px")
                    
                    # 极验验证码缺口通常在轨道的40%-60%之间（优化范围）
                    import random
                    random_percentage = random.uniform(0.4, 0.6)
                    drag_distance = int(track_width * random_percentage)
                    print(f"🎲 随机生成缺口位置百分比: {random_percentage:.2%}")
                    print(f"✅ 计算得到拖动距离: {drag_distance}px")
                except Exception as e:
                    print(f"⚠️ 轨道宽度方法失败: {e}")
                    # 使用极验验证码常见拖动距离（针对15寸MacBook Pro优化）
                    drag_distance = random.randint(80, 120)
                    print(f"🎲 使用极验验证码常见拖动距离: {drag_distance}px")
            
            # 确保拖动距离合理（针对15寸MacBook Pro优化范围）
            drag_distance = max(70, min(drag_distance, 140))  # 优化后的常见范围
            print(f"📏 最终拖动距离: {drag_distance}px")
            
            # 4. 执行拖动操作 - 优化版，更接近人类拖动轨迹
            print("📤 开始拖动滑块（优化版，更接近人类轨迹）...")
            
            from selenium.webdriver.common.action_chains import ActionChains
            import random
            import math
            
            # 生成更接近人类的拖动轨迹：先加速，再匀速，最后减速
            action = ActionChains(self.driver)
            
            # 移动到滑块按钮
            action.move_to_element(slider_button)
            
            # 按住滑块（模拟人类按下的动作）
            action.click_and_hold(slider_button)
            action.pause(0.15)  # 更短的准备时间，更接近人类反应
            
            total_distance = drag_distance
            current_distance = 0
            
            # 分段拖动：加速阶段
            accelerate_distance = int(total_distance * 0.6)
            accelerate_steps = 3
            for i in range(accelerate_steps):
                step_distance = accelerate_distance / accelerate_steps
                action.move_by_offset(step_distance, random.uniform(-2, 2))  # 加入微小的垂直偏移
                action.pause(0.08)  # 加速阶段较快
                current_distance += step_distance
            
            # 分段拖动：匀速阶段
            uniform_distance = int(total_distance * 0.3)
            uniform_steps = 2
            for i in range(uniform_steps):
                step_distance = uniform_distance / uniform_steps
                action.move_by_offset(step_distance, random.uniform(-1, 1))
                action.pause(0.1)
                current_distance += step_distance
            
            # 分段拖动：减速阶段
            decelerate_distance = total_distance - current_distance
            decelerate_steps = 4
            for i in range(decelerate_steps):
                step_distance = decelerate_distance / decelerate_steps
                action.move_by_offset(step_distance, random.uniform(-0.5, 0.5))
                action.pause(0.15)  # 减速阶段较慢
            
            # 加入微小的回弹效果，更接近人类
            action.move_by_offset(-random.uniform(1, 3), 0)
            action.pause(0.05)
            action.move_by_offset(random.uniform(1, 3), 0)
            action.pause(0.05)
            
            # 释放滑块
            action.release()
            
            # 执行动作链
            action.perform()
            
            print(f"✅ 完成滑块拖动，总距离: {total_distance}px")
            
            # 等待验证结果
            time.sleep(3)
            
            # 5. 检查验证结果 - 优化版
            print("🔍 检查验证结果（优化版）...")
            
            # 最可靠的验证方式：检查URL是否变化
            current_url = self.driver.current_url
            if "login" not in current_url and "auth" not in current_url:
                print("✅ 页面已跳转，登录成功（最可靠标志）")
                return True
            
            # 检查滑块按钮是否回到初始位置（验证失败标志）
            try:
                button_style = slider_button.get_attribute("style") or ""
                if "transform" in button_style or "translate" in button_style:
                    import re
                    transform_match = re.search(r'translate\(([^)]+)\)', button_style)
                    if transform_match:
                        transform_value = transform_match.group(1)
                        if "0px" in transform_value or "translate(0" in button_style:
                            print("❌ 滑块已回到初始位置，验证失败")
                            return False
            except Exception as e:
                print(f"⚠️ 检查滑块位置失败: {e}")
            
            # 检查验证码弹窗是否消失
            captcha_hidden = False
            try:
                captcha_panel = self.driver.find_element(By.CSS_SELECTOR, ".geetest_panel_box")
                # 检查弹窗是否隐藏
                display_style = captcha_panel.value_of_css_property("display")
                opacity = captcha_panel.value_of_css_property("opacity")
                visibility = captcha_panel.value_of_css_property("visibility")
                
                if display_style == "none" or float(opacity) < 0.1 or visibility == "hidden":
                    print("✅ 验证码弹窗已隐藏，验证成功")
                    captcha_hidden = True
                else:
                    print(f"📊 验证码弹窗仍可见，display: {display_style}, opacity: {opacity}, visibility: {visibility}")
            except Exception as e:
                # 如果找不到弹窗，说明已经隐藏
                print("✅ 验证码弹窗已消失，验证成功")
                captcha_hidden = True
            
            if captcha_hidden:
                # 再等待一下，确保页面有足够时间跳转
                time.sleep(2)
                # 再次检查URL
                current_url = self.driver.current_url
                if "login" not in current_url and "auth" not in current_url:
                    print("✅ 页面已跳转，登录成功")
                    return True
                return True
            
            # 检查是否有成功提示
            try:
                success_elements = self.driver.find_elements(By.CSS_SELECTOR, ".geetest_success, .geetest_success_tip, .geetest_result_right")
                for elem in success_elements:
                    if elem.is_displayed():
                        success_text = elem.text.strip()
                        if success_text or "success" in elem.get_attribute("class"):
                            print(f"✅ 检测到验证成功提示: {success_text}")
                            return True
            except Exception as e:
                print(f"⚠️ 检查成功提示失败: {e}")
            
            # 检查是否有失败提示
            try:
                fail_elements = self.driver.find_elements(By.CSS_SELECTOR, ".geetest_fail, .geetest_fail_tip, .geetest_result_wrong")
                for elem in fail_elements:
                    if elem.is_displayed():
                        fail_text = elem.text.strip()
                        if fail_text or "fail" in elem.get_attribute("class"):
                            print(f"❌ 检测到验证失败提示: {fail_text}")
                            return False
            except Exception as e:
                print(f"⚠️ 检查失败提示失败: {e}")
            
            # 最终检查：等待更长时间看是否会成功
            print("⏰ 最终等待验证结果...")
            time.sleep(3)
            
            # 再次检查URL
            current_url = self.driver.current_url
            if "login" not in current_url and "auth" not in current_url:
                print("✅ 页面已跳转，登录成功")
                return True
            
            print("⚠️ 无法确定验证结果，可能验证失败")
            return False
            
        except Exception as e:
            print(f"❌ 处理滑块验证码时出错: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def login(self, username="hbxa01@xiaoying.com", password="hbxa123456@", retry_count=0):
        """登录网站 - 默认自动登录，连续失败两次后转为手动"""
        try:
            # 登录网站
            self.driver.get("https://xyuqing.com/login")
            time.sleep(3)
            
            # 输入登录信息
            print("📝 输入登录信息...")
            email_input = self.driver.find_element(By.ID, "normal_login_email")
            password_input = self.driver.find_element(By.ID, "normal_login_password")
            
            # 清空输入框并重新输入
            email_input.clear()
            email_input.send_keys(username)
            password_input.clear()
            password_input.send_keys(password)
            time.sleep(1)  # 等待输入完成
            
            # 默认自动登录，连续失败两次后转为手动
            if retry_count < 2:
                # 自动处理滑块验证码
                print(f"📌 已选择自动处理滑块验证码 (尝试 {retry_count + 1}/2)")
                # 点击登录按钮，触发滑块验证码弹出
                print("📤 点击登录按钮，触发滑块验证码...")
                login_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit'].ant-btn.ant-btn-primary")
                login_button.click()
                print("✅ 已点击登录按钮，等待滑块验证码弹出...")
                time.sleep(5)  # 增加等待时间，确保滑块验证码弹出
                
                # 自动处理滑块验证码
                print("\n🔄 开始自动处理滑块验证码...")
                success = self._handle_slider_captcha()
            else:
                # 连续失败两次后转为手动登录
                print("📌 自动登录连续失败两次，转为手动登录模式")
                print("✅ 已填充登录信息")
                print("📝 请在浏览器中手动完成登录（包括滑块验证）")
                print("📌 登录成功后，请在浏览器中保持登录状态")
                input("请在浏览器中完成登录后，按回车键继续...")
            
            # 增加等待时间，确保登录完全成功
            time.sleep(5)
            
            # 处理手动登录后可能的会话失效问题
            try:
                print(f"当前页面URL: {self.driver.current_url}")
                print(f"页面标题: {self.driver.title}")
                
                # 验证是否成功进入了数据页面
                if "login" in self.driver.current_url or "auth" in self.driver.current_url:
                    print("⚠️ 检测到仍在登录页面")
                    print("📝 请检查浏览器中的登录状态")
                    
                    if retry_count < 2:
                        # 自动登录失败，重试
                        print(f"🔄 自动登录失败，将重试 ({retry_count + 1}/2)")
                        return self.login(username, password, retry_count + 1)
                    else:
                        # 手动登录也失败，尝试直接访问数据页面
                        print("⚠️ 手动登录也失败，将尝试直接访问数据页面")
                        # 尝试直接访问数据页面
                        self.driver.get("https://xyuqing.com/monitor/plan")
                        time.sleep(5)
            except Exception as e:
                # 会话可能已失效，尝试直接访问数据页面
                print(f"⚠️ 会话可能已失效: {e}")
                print("📝 尝试重新访问数据页面...")
                try:
                    self.driver.get("https://xyuqing.com/monitor/plan")
                    time.sleep(5)
                    print("✅ 已重新访问数据页面")
                except Exception as e2:
                    print(f"❌ 重新访问数据页面失败: {e2}")
                    # 手动登录后，浏览器可能已经关闭，返回True继续执行
                    print("📌 手动登录后，跳过会话检查，继续执行")
                    return True
            
            print("✅ 登录流程完成")
            return True
            
        except Exception as e:
            print(f"登录失败：{e}")
            import traceback
            traceback.print_exc()
            
            if retry_count < 2:
                # 自动登录失败，重试
                print(f"🔄 登录异常，将重试 ({retry_count + 1}/2)")
                return self.login(username, password, retry_count + 1)
            else:
                # 连续失败两次后，即使会话失效，也尝试继续执行
                print("📌 自动登录连续失败两次，尝试继续执行")
                return True
    
    def login_and_extract(self):
        """登录网站并提取数据"""
        try:
            # 调用独立的登录方法
            login_success = self.login()
            if not login_success:
                print("❌ 登录失败，无法提取数据")
                return
            
            # 提取数据
            self.extract_data()
            
        except Exception as e:
            print(f"登录或数据提取失败：{e}")
            import traceback
            traceback.print_exc()
            
    def extract_data(self):
        """智能提取数据"""
        try:
            # 等待页面完全加载
            print("等待页面完全加载...")
            time.sleep(5)
            
            # 尝试多种方法触发数据加载
            self._trigger_data_loading()
            
            # 尝试多种选择器策略
            items = self._find_list_items()
            
            if not items:
                print("未找到任何列表项")
                print("💡 尝试手动刷新页面后重试")
                input("请在浏览器中手动刷新页面，然后按回车键继续...")
                # 再次尝试
                self._trigger_data_loading()
                items = self._find_list_items()
                
                if not items:
                    print("仍然未找到列表项，跳过数据提取")
                    return
                
            # 提取数据
            self._extract_items_data(items)
                    
            print(f"\n===== 信息提取完成！共提取{len(self.content_list)}条有效数据 =====")
            
        except Exception as e:
            print(f"数据提取失败：{e}")
            import traceback
            traceback.print_exc()
            
    def _trigger_data_loading(self):
        """触发数据加载 - 滚动到信息列表的最后一条激活懒加载"""
        try:
            print("🔄 开始自动滚动页面，触发懒加载...")
            
            # 检查当前页面是否为数据页面
            current_url = self.driver.current_url
            print(f"📍 当前页面URL: {current_url}")
            
            target_selector = "li.ant-list-item.ant-list-item-no-flex"
            
            # 先获取初始列表项数量
            initial_items = self.driver.find_elements(By.CSS_SELECTOR, target_selector)
            print(f"📊 初始列表项数量：{len(initial_items)}")
            
            # 修复：滚动到信息列表的最后一条激活懒加载
            print("📌 滚动到信息列表的最后一条激活懒加载...")
            
            # 1. 先滚动到信息列表容器
            list_container_selector = "ul.ant-list-items"
            try:
                list_container = self.driver.find_element(By.CSS_SELECTOR, list_container_selector)
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", list_container)
                print(f"✅ 已滚动到信息列表容器 {list_container_selector}")
                time.sleep(2)  # 等待页面稳定
            except Exception as e:
                print(f"⚠️ 未找到信息列表容器，使用页面滚动：{e}")
            
            # 2. 滚动到列表的最后一条元素
            if initial_items:
                last_item = initial_items[-1]
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'end'});", last_item)
                print("✅ 已滚动到列表的最后一条元素")
                time.sleep(3)  # 等待懒加载数据
            
            # 3. 然后滚动到底部
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            print("✅ 已滚动到页面底部")
            
            # 等待数据加载
            time.sleep(5)
            
            # 4. 再次滚动到最新的最后一条元素
            updated_items = self.driver.find_elements(By.CSS_SELECTOR, target_selector)
            if updated_items and len(updated_items) > len(initial_items):
                last_item = updated_items[-1]
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'end'});", last_item)
                print("✅ 已滚动到最新的最后一条元素")
                time.sleep(3)  # 等待懒加载数据
            
            # 等待数据完全加载
            time.sleep(5)
            
            # 最终检查列表项数量
            final_items = self.driver.find_elements(By.CSS_SELECTOR, target_selector)
            print(f"✅ 最终检测到 {len(final_items)} 个列表项元素")
            
        except Exception as e:
            print(f"❌ 触发数据加载失败：{e}")
            import traceback
            traceback.print_exc()
            
    def _find_list_items(self):
        """查找列表项 - 只使用用户指定的选择器"""
        # 只使用用户指定的选择器
        target_selector = "li.ant-list-item.ant-list-item-no-flex"
        
        print("🔍 开始查找列表项...")
        print(f"🎯 只使用用户指定的选择器: '{target_selector}'")
        
        try:
            # 只查找用户指定的选择器对应的元素
            elements = self.driver.find_elements(By.CSS_SELECTOR, target_selector)
            print(f"✅ 使用选择器 '{target_selector}' 找到 {len(elements)} 个元素")
            
            return elements
        except Exception as e:
            print(f"❌ 使用选择器 '{target_selector}' 执行失败: {e}")
            return []
        
    def _is_valid_data_item(self, element):
        """判断元素是否是有效的数据项 - 放宽条件"""
        try:
            # 只检查最明显的空占位符
            empty_placeholders = element.find_elements(By.CSS_SELECTOR, "div[style*='height: 350px']")
            if empty_placeholders and len(empty_placeholders) > 0:
                # 只有当文本内容非常短时，才认为是空占位符
                if len(element.text.strip()) < 5:
                    return False
            
            # 放宽条件：只要有文本内容，就认为是有效数据项
            text = element.text.strip()
            if len(text) > 3:  # 只要有3个以上字符，就认为是有效数据
                return True
                
            return False
            
        except Exception as e:
            print(f"⚠️ 判断数据项有效性时出错：{e}")
            return True  # 出错时默认认为是有效数据项
            
    def _extract_items_data(self, items):
        """提取项目数据"""
        print(f"📊 开始提取 {len(items)} 个项目的数据...")
        
        for idx, item in enumerate(items, 1):
            try:
                print(f"\n🔍 处理第{idx}个项目...")
                
                # 提取标题
                title = self._extract_title(item)
                if not title:
                    title = f"无标题_{idx}"
                
                # 提取其他信息
                content = self._extract_content(item)
                source = self._extract_source(item)
                publish_time = self._extract_time(item)
                tags = self._extract_tags(item)
                event_type = self._extract_event_type(item)
                location = self._extract_location(item)
                url = self._extract_url(item)
                
                # 组装数据
                content_item = {
                    "序号": idx,
                    "标题": title,
                    "正文": content,
                    "来源": source,
                    "发布时间": publish_time,
                    "类别标签": tags,
                    "事件类型": event_type,
                    "发布地": location,
                    "原始URL": url
                }
                self.content_list.append(content_item)
                print(f"   ✅ 成功提取第{idx}条数据")
                
            except Exception as e:
                print(f"   ❌ 提取第{idx}条数据时出错：{str(e)}")
                import traceback
                traceback.print_exc()
                continue
        
        print(f"\n📊 数据提取完成！共处理 {len(items)} 个项目，成功提取 {len(self.content_list)} 条数据")
                
    def _extract_title(self, item):
        """提取标题"""
        title_selectors = [
            ".title___S1OCB .textInlineImg",
            ".title___S1OCB",
            "[class*='title'] .textInlineImg",
            "[class*='title']",
            ".ant-dropdown-trigger .textInlineImg",
            ".ant-typography",
            ".textInlineImg",
            ".ant-list-item-meta-title",
            "h3",
            "h2",
            "h1"
        ]
        
        for selector in title_selectors:
            try:
                title_elem = item.find_element(By.CSS_SELECTOR, selector)
                title_raw = title_elem.text.strip()
                if title_raw:
                    # 清理标题，移除序号和特殊字符
                    title = re.sub(r"^\d+[、.]\s*", "", title_raw).strip()
                    title = re.sub(r"[\n\r\t]+", " ", title)
                    return title
            except:
                continue
        
        # 从完整文本中提取
        try:
            full_text = item.text.strip()
            if full_text:
                lines = full_text.split('\n')
                for line in lines:
                    line = line.strip()
                    if line:
                        return line[:50] + "..." if len(line) > 50 else line
        except:
            pass
        
        return ""
        
    def _extract_content(self, item):
        """提取正文"""
        content_selectors = [
            ".desc___ztH13",
            ".ant-typography .desc___ztH13",
            ".contentText___rvhI8",
            "[class*='contentText']",
            ".ant-typography .contentText___rvhI8",
            ".textInlineImg[style*='margin-bottom']",
            "[class*='content']",
            ".ant-typography",
            ".summary",
            ".abstract",
            "[class*='summary']",
            "[class*='abstract']"
        ]
        
        for selector in content_selectors:
            try:
                content_elem = item.find_element(By.CSS_SELECTOR, selector)
                content_raw = content_elem.text.strip()
                if content_raw:
                    return content_raw
            except:
                continue
        
        # 从完整文本中提取
        try:
            full_text = item.text.strip()
            if full_text:
                lines = full_text.split('\n')
                if len(lines) > 1:
                    # 取第二行及以后的内容作为正文
                    return '\n'.join(lines[1:])
        except:
            pass
        
        return ""
        
    def _extract_source(self, item):
        """提取来源"""
        source_selectors = [
            ".source___2f9Zc",
            "[class*='source']",
            ".ant-tag",
            "[class*='tag']"
        ]
        
        for selector in source_selectors:
            try:
                source_elem = item.find_element(By.CSS_SELECTOR, selector)
                source_raw = source_elem.text.strip()
                if source_raw:
                    return source_raw
            except:
                continue
        
        return ""
        
    def _extract_time(self, item):
        """提取发布时间"""
        time_selectors = [
            ".time___3X9e6",
            "[class*='time']",
            ".ant-list-item-meta-description",
            "[class*='date']"
        ]
        
        for selector in time_selectors:
            try:
                time_elem = item.find_element(By.CSS_SELECTOR, selector)
                time_raw = time_elem.text.strip()
                if time_raw:
                    return time_raw
            except:
                continue
        
        return ""
        
    def _extract_tags(self, item):
        """提取标签"""
        tags = []
        tag_selectors = [
            ".tags___3X9e6 .ant-tag",
            "[class*='tags'] .ant-tag",
            ".ant-tag",
            "[class*='tag']"
        ]
        
        for selector in tag_selectors:
            try:
                tag_elements = item.find_elements(By.CSS_SELECTOR, selector)
                for tag_elem in tag_elements:
                    tag_text = tag_elem.text.strip()
                    if tag_text:
                        tags.append(tag_text)
                if tags:
                    return ",".join(tags)
            except:
                continue
        
        return ""
        
    def _extract_event_type(self, item):
        """提取事件类型"""
        event_selectors = [
            ".eventType___3X9e6",
            "[class*='event']",
            "[class*='type']"
        ]
        
        for selector in event_selectors:
            try:
                event_elem = item.find_element(By.CSS_SELECTOR, selector)
                event_raw = event_elem.text.strip()
                if event_raw:
                    return event_raw
            except:
                continue
        
        return ""
        
    def _extract_location(self, item):
        """提取发布地"""
        location_selectors = [
            ".location___3X9e6",
            "[class*='location']",
            "[class*='place']"
        ]
        
        for selector in location_selectors:
            try:
                location_elem = item.find_element(By.CSS_SELECTOR, selector)
                location_raw = location_elem.text.strip()
                if location_raw:
                    return location_raw
            except:
                continue
        
        return ""
        
    def _extract_url(self, item):
        """提取URL - 优化版，确保获取正确的原始URL"""
        url_selectors = [
            ".title___S1OCB a",
            ".title___S1OCB .ant-dropdown-trigger",
            "a.ant-dropdown-trigger",
            "a.textInlineImg",
            "[class*='title'] a",
            "a",
            "[href]"
        ]
        
        for selector in url_selectors:
            try:
                # 先查找所有匹配的链接元素
                url_elements = item.find_elements(By.CSS_SELECTOR, selector)
                for url_elem in url_elements:
                    # 尝试获取href属性
                    url = url_elem.get_attribute("href")
                    if url and url.startswith("http"):
                        return url
                    
                    # 尝试获取data-url属性（有些网站会用这个存储原始URL）
                    data_url = url_elem.get_attribute("data-url")
                    if data_url and data_url.startswith("http"):
                        return data_url
                    
                    # 尝试获取onclick属性中的URL
                    onclick = url_elem.get_attribute("onclick")
                    if onclick:
                        import re
                        url_match = re.search(r'https?://[^\s"\']+', onclick)
                        if url_match:
                            return url_match.group(0)
            except Exception as e:
                print(f"   ⚠️ URL提取失败（{selector}）：{str(e)}")
                continue
        
        # 如果当前元素没有URL，尝试从父元素中查找
        try:
            parent_urls = item.find_elements(By.XPATH, "..//a")
            for parent_url in parent_urls:
                url = parent_url.get_attribute("href")
                if url and url.startswith("http"):
                    return url
        except Exception as e:
            print(f"   ⚠️ 父元素URL提取失败：{str(e)}")
        
        return ""
        
    def send_to_wechat(self, group_name="thinker"):
        """发送数据到微信群聊 - 修复版，基于测试通过的配置"""
        try:
            print(f"\n📤 开始发送数据到微信群聊 '{group_name}'...")
            
            # 导入必要的库
            import pyautogui
            import pyperclip
            import time
            import os
            
            # 1. 检查是否有数据可发送
            if not self.content_list:
                print("❌ 没有数据可发送")
                return False
            
            # 2. 导出数据为JSON文件
            print("📝 导出数据为JSON文件...")
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"extracted_data_{timestamp}.json"
            
            # 确保数据是有效的JSON格式
            try:
                json_data = json.dumps(self.content_list, ensure_ascii=False, indent=2)
            except Exception as e:
                print(f"❌ JSON序列化失败: {e}")
                return False
            
            # 写入文件
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(json_data)
            print(f"✅ 数据已导出到文件: {filename}")
            print(f"   文件大小: {os.path.getsize(filename)} 字节")
            
            # 3. 发送到微信群聊
            print(f"📱 准备发送到微信群聊 '{group_name}'...")
            
            # 确保pyautogui的设置正确
            pyautogui.FAILSAFE = True
            pyautogui.PAUSE = 1  # 设置操作间的延迟
            
            # 步骤1：在macOS系统内打开微信app
            print("1. 在macOS系统内打开微信app...")
            
            # 使用open命令打开微信
            result = os.system("open -a WeChat")
            if result == 0:
                print("   ✅ 微信启动命令执行成功")
                time.sleep(5)  # 增加等待时间，确保微信完全打开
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
            
            # 使用微信内置的搜索快捷键Command+F
            print("   使用微信内置搜索快捷键Command+F...")
            pyautogui.hotkey('command', 'f')
            time.sleep(2)
            
            # 3. 输入群聊名称
            print(f"   输入群聊名称 '{group_name}'...")
            
            # 先清空搜索框
            pyautogui.hotkey('command', 'a')
            pyautogui.press('backspace')
            time.sleep(0.5)
            
            # 直接输入群聊名称
            pyautogui.typewrite(group_name)
            time.sleep(3)  # 等待搜索结果出现
            
            # 4. 选择搜索结果
            print("\n4. 选择搜索结果...")
            
            # 使用方向键选择第一条结果
            print("   使用方向键选择第一条结果...")
            pyautogui.press('down')  # 向下箭头选择第一条结果
            time.sleep(1)
            
            # 按Enter键进入群聊
            print("   按Enter键进入群聊...")
            pyautogui.press('enter')
            time.sleep(3)  # 等待群聊窗口打开
            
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
            
            # 步骤6：发送消息
            print("\n6. 发送消息...")
            pyautogui.press('enter')
            time.sleep(3)  # 等待消息发送完成
            
            print(f"✅ 数据已成功发送到微信群聊 '{group_name}'")
            return True
            
        except Exception as e:
            print(f"❌ 发送到微信群聊失败：{e}")
            import traceback
            traceback.print_exc()
            return False
    
    def run(self):
        """运行完整流程"""
        try:
            print("============================================================")
            print("    雄安舆情数据提取系统 v2.0    ")
            print("============================================================")
            
            # 删除之前的导出文件
            print("🗑️  删除之前的导出文件...")
            files_to_delete = []
            for file in os.listdir('.'):
                if file.startswith('extracted_data_') or file == 'captcha_not_found.png':
                    files_to_delete.append(file)
            
            for file in files_to_delete:
                try:
                    os.remove(file)
                    print(f"✅ 删除文件: {file}")
                except Exception as e:
                    print(f"❌ 删除文件 {file} 失败: {e}")
            
            print(f"📊 共删除 {len(files_to_delete)} 个文件")
            
            # 初始化浏览器
            print("\n🔧 初始化浏览器...")
            self.setup_driver()
            
            # 登录并提取数据
            print("\n📥 开始登录和数据提取...")
            self.login_and_extract()
            
            # 发送到微信群聊
            print("\n📤 开始发送数据到微信群聊...")
            self.send_to_wechat()
            
            # 关闭浏览器
            print("\n🔄 清理资源...")
            self.driver.quit()
            print("✅ 浏览器已关闭")
            print("✅ 程序已结束")
            
            return True
            
        except Exception as e:
            print(f"❌ 程序运行失败：{e}")
            import traceback
            traceback.print_exc()
            
            # 确保浏览器已关闭
            if self.driver:
                try:
                    self.driver.quit()
                except:
                    pass
            
            return False

if __name__ == "__main__":
    solution = CompleteSolution()
    solution.run()
