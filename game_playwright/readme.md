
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

pyinstaller --noconsole --onedir --uac-admin --add-data "img/*;img" --add-data "ms-playwright;ms-playwright" --paths "./" --name=shtz_game game_main.py

pyinstaller --onedir --uac-admin --add-data "img/*;img" --paths "./" --name=shtz_game game_main.py

local_browsers

powershell 临时启动

$env:PYTHONPATH="D:\b\gitpmc\gameScript"
C:\Users\mykni\AppData\Local\Programs\Python\Python310\python.exe -m pmcWinTool.shanhetuzhiBoxV2.shanhetuzhiBoxV2_win_main

pyinstaller ^
  --onedir ^
  --noconsole ^
  --clean ^
  --name MyTool ^
  --hidden-import=playwright.sync_api ^
  --add-data "ms-playwright;ms-playwright" ^
  main.py
  
  
```


