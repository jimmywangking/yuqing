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
            
            # 尝试1：直接使用chromedriver路径
            try:
                self.driver = webdriver.Chrome(executable_path=found_chromedriver, options=chrome_options)
                print("✅ 浏览器成功打开！")
                print(f"📊 浏览器标题：{self.driver.title}")
                print(f"📊 当前URL：{self.driver.current_url}")
                return
            except Exception as e:
                print(f"⚠️ 直接使用chromedriver路径失败：{e}")
            
            # 尝试2：使用Service类
            try:
                from selenium.webdriver.chrome.service import Service
                service = Service(found_chromedriver)
                self.driver = webdriver.Chrome(service=service, options=chrome_options)
                print("✅ 浏览器成功打开！")
                print(f"📊 浏览器标题：{self.driver.title}")
                print(f"📊 当前URL：{self.driver.current_url}")
                return
            except Exception as e:
                print(f"⚠️ 使用Service类失败：{e}")
            
            # 所有尝试都失败
            print("❌ 无法使用本地ChromeDriver，且无法访问Google下载新版本")
            print("💡 解决方案：")
            print("1. 手动下载与Chrome 142.0.7444.176匹配的ChromeDriver")
            print("   中国可用下载地址：")
            print("   - https://registry.npmmirror.com/binary.html?path=chromedriver/")
            print("   - https://npm.taobao.org/mirrors/chromedriver/")
            print("2. 将下载的chromedriver放入当前目录或chromedriver-mac-x64目录")
            print("3. 或降级Chrome浏览器到版本140")
            raise
        else:
            print("❌ 未找到本地ChromeDriver")
            print("💡 解决方案：")
            print("1. 手动下载与Chrome 142.0.7444.176匹配的ChromeDriver")
            print("   中国可用下载地址：")
            print("   - https://registry.npmmirror.com/binary.html?path=chromedriver/")
            print("   - https://npm.taobao.org/mirrors/chromedriver/")
            print("2. 将下载的chromedriver放入当前目录或chromedriver-mac-x64目录")
            raise
    except Exception as e:
        print(f"❌ 浏览器初始化失败：{e}")
        import traceback
        traceback.print_exc()
        raise