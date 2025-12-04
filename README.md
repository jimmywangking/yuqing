# 舆情数据提取系统

## 项目简介

舆情数据提取系统是一个自动化工具，用于从指定网站提取舆情数据并发送到微信群聊。该系统使用Selenium WebDriver进行网页自动化，能够处理登录、滑块验证码、数据提取和微信发送等功能。

## 功能特性

### 1. 浏览器自动化
- 支持ChromeDriver自动管理
- 优先使用本地ChromeDriver，降级使用webdriver_manager
- 支持多种Chrome选项配置

### 2. 登录功能
- 自动填充登录信息
- 支持极验滑块验证码自动处理
- 连续失败2次后自动切换到手动登录模式
- 手动登录后可继续执行后续流程

### 3. 数据提取
- 使用CSS选择器 `li.ant-list-item.ant-list-item-no-flex` 提取数据
- 支持懒加载（滚动到列表最后一条激活）
- 提取完整的数据字段：标题、正文、来源、发布时间、类别标签、事件类型、发布地、原始URL
- 导出为格式化的JSON文件

### 4. 微信发送
- 支持macOS微信自动化
- 使用系统命令 `open -a WeChat` 打开微信
- 使用微信内置快捷键 `Command+F` 进行搜索
- 自动输入群聊名称并选择结果
- 自动粘贴并发送JSON数据

### 5. 错误处理
- 完善的异常处理机制
- 详细的日志输出
- 支持重试机制

## 技术栈

- Python 3
- Selenium WebDriver
- ChromeDriver
- pyautogui
- pyperclip
- unittest

## 安装和运行

### 环境要求

- Python 3.9+
- macOS系统
- Chrome浏览器
- 微信（已登录）

### 安装依赖

```bash
# 安装selenium
pip3 install selenium

# 安装webdriver_manager（用于自动下载ChromeDriver）
pip3 install webdriver_manager

# 安装pyautogui和pyperclip（用于微信自动化）
pip3 install pyautogui pyperclip

# 安装测试依赖（可选）
pip3 install pytest unittest
```

### 配置ChromeDriver

1. 下载与Chrome浏览器版本匹配的ChromeDriver
2. 将ChromeDriver放入项目目录或 `chromedriver-mac-x64` 子目录
3. 确保ChromeDriver有执行权限：
   ```bash
   chmod +x chromedriver
   ```

### 运行程序

```bash
python3 complete_solution.py
```

## 使用说明

1. **运行程序**：执行 `python3 complete_solution.py`
2. **登录**：
   - 程序会自动填充登录信息
   - 尝试自动处理滑块验证码
   - 连续失败2次后，按提示手动完成登录
   - 登录成功后按回车键继续
3. **数据提取**：
   - 程序会自动滚动页面，触发懒加载
   - 提取所有匹配选择器的数据
4. **微信发送**：
   - 程序会自动打开微信
   - 搜索指定群聊（默认：thinker）
   - 发送提取的数据

## 项目结构

```
xyuqing/
├── complete_solution.py          # 主程序文件
├── test_complete_solution.py     # 完整测试文件
├── test_wechat_send.py           # 微信发送测试文件
├── test_wechat_send_only.py      # 微信发送独立测试
├── test_wechat_debug.py          # 微信发送调试文件
├── chromedriver                 # ChromeDriver（可选）
├── chromedriver-mac-x64/         # ChromeDriver目录（可选）
│   └── chromedriver
├── wechat_screenshots/          # 微信发送截图（调试用）
└── extracted_data_*.json        # 导出的数据文件（动态生成）
```

## 核心类和方法

### CompleteSolution类

| 方法 | 功能 |
|------|------|
| `setup_driver()` | 初始化浏览器驱动 |
| `login()` | 登录网站，处理验证码 |
| `_handle_slider_captcha()` | 处理极验滑块验证码 |
| `login_and_extract()` | 登录并提取数据 |
| `extract_data()` | 提取数据 |
| `_trigger_data_loading()` | 触发懒加载 |
| `_find_list_items()` | 查找列表项 |
| `_extract_items_data()` | 提取项目数据 |
| `send_to_wechat()` | 发送数据到微信群聊 |
| `run()` | 运行完整流程 |

## 注意事项

1. **滑块验证码**：
   - 极验滑块验证码自动处理有一定失败率
   - 连续失败2次后会自动切换到手动模式
   - 建议手动完成滑块验证以确保成功

2. **微信自动化**：
   - 确保微信已登录
   - 支持macOS微信，使用系统命令和快捷键
   - 会自动搜索并选择第一个群聊结果

3. **数据提取**：
   - 使用指定CSS选择器 `li.ant-list-item.ant-list-item-no-flex`
   - 支持懒加载，会滚动到列表最后一条
   - 导出的JSON文件包含完整数据字段

4. **浏览器兼容性**：
   - 支持Chrome浏览器
   - 需要与Chrome版本匹配的ChromeDriver
   - 支持本地ChromeDriver优先

## 测试说明

### 运行完整测试

```bash
python3 -m unittest test_complete_solution.py
```

### 运行微信发送测试

```bash
# 运行微信发送独立测试
python3 test_wechat_send_only.py

# 运行微信发送详细调试
python3 test_wechat_debug.py
```

## 常见问题解决

1. **ChromeDriver版本不匹配**：
   - 下载与Chrome浏览器版本匹配的ChromeDriver
   - 放入项目目录或 `chromedriver-mac-x64` 子目录

2. **滑块验证码失败**：
   - 手动完成滑块验证
   - 按回车键继续执行

3. **微信发送失败**：
   - 确保微信已登录
   - 检查群聊名称是否正确
   - 查看 `wechat_screenshots` 目录下的截图进行调试

4. **会话失效**：
   - 程序已修复手动登录后的会话管理问题
   - 手动登录后可继续执行后续流程

## 版本历史

### v2.0 (2025-12-02)
- 修复了手动登录后的会话管理问题
- 优化了微信发送功能，使用快捷键和方向键
- 完善了懒加载处理
- 增加了详细的测试和调试脚本
- 优化了错误处理和日志输出

### v1.0 (2025-11-30)
- 初始版本
- 支持登录、数据提取和微信发送
- 支持滑块验证码自动处理
- 支持懒加载

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request。

## 联系方式

如有问题或建议，请通过以下方式联系：

- 项目地址：https://github.com/jimmywangking/yuqing
- 邮箱：jimmywangking@163.com

---

**注意**：本项目仅供学习和研究使用，请勿用于商业用途。使用本项目时，请遵守相关网站的使用条款和法律法规。