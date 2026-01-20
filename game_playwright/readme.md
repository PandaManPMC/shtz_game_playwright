
### 打包

```

pip install keyboard
pip install pyautogui
pip install pyperclip
pip install numpy

# 安装完整版 OpenCV（包含主要模块）
pip install opencv-python

# 安装 Playwright Python 库
pip install playwright

# 安装浏览器（Chromium、Firefox、WebKit）
playwright install

# 或只安装 Chromium
playwright install chromium

打包
pyinstaller --onedir --uac-admin --add-data "img/*;img" --paths "./" --name=shtz_game game_main.py

打包后 把 ms-playwright 复制与 exe 同级目录
  
```


