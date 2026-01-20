import os
import sys
import time

from playwright.sync_api import sync_playwright
from threading import Semaphore

# goto 和 启动浏览器的限流阀，不限流 dns 及网络栈会被击穿，导致浏览器启动
GOTO_SEM = Semaphore(1)  # 建议 1~2
BROWSER_SEM = Semaphore(1)


def resource_path(*paths):
    if getattr(sys, 'frozen', False):
        # onedir / onefile 都适用
        base = os.path.dirname(sys.executable)
    else:
        base = os.getcwd()
    return os.path.join(base, *paths)


def get_base_dir():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.getcwd()


def find_chromium():
    base = os.path.join(get_base_dir(), "ms-playwright")

    if not os.path.exists(base):
        raise RuntimeError(f"ms-playwright 不存在: {base}")

    for root, dirs, files in os.walk(base):
        if "chrome.exe" in files:
            chrome = os.path.join(root, "chrome.exe")
            print(f"[FOUND CHROMIUM] {chrome}")
            return chrome

    raise RuntimeError("在 ms-playwright 中未找到 chrome.exe")


def open_chrome(url: str, username: str, wight=1280, height=720, position_x=0,position_y=0,
                devtools: bool = False, user_data_path='user_data'):
    if "" == url:
        url = 'https://blog.pandamancoin.com/'
    return open_chrome_launch_persistent_context(url, username, wight, height,
                                                 position_x, position_y, devtools, user_data_path)


def open_chrome_launch_persistent_context(url: str, username: str, wight=1280, height=720, position_x=0, position_y=0,
                                          devtools: bool = False, user_data_path='user_data'):
    user_dir = f"{user_data_path}/{username}"
    print(f'用户数据 {user_dir}')
    chromium_path = find_chromium()
    with BROWSER_SEM:
        pw = sync_playwright().start()
        context = pw.chromium.launch_persistent_context(
            executable_path=chromium_path,
            user_data_dir=user_dir,
            headless=False,
            devtools=devtools,
            viewport={"width": wight, "height": height},
            screen={"width": wight, "height": height},
            args=[
                "--enable-gpu-rasterization",
                "--enable-accelerated-video-decode",
                "--ignore-gpu-blocklist",

                "--mute-audio",
                "--autoplay-policy=no-user-gesture-required",
                "--use-fake-ui-for-media-stream",
                "--allow-running-insecure-content",
                "--disable-blink-features=AutomationControlled",

                "--no-sandbox",
                "--disable-setuid-sandbox",

                f"--window-position={position_x},{position_y}",
                f"--window-size={wight},{height}",
            ]
        )
        time.sleep(2)

    main_page = context.new_page()
    main_page.set_extra_http_headers({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123 Safari/537.36",
        "Accept-Language": "zh-CN,zh;q=0.9",
    })

    # 监听自动开的新 page 自动关闭
    def on_new_page(new_page):
        if new_page != main_page:
            print(f"{username} 检测到异常新标签页，自动关闭")
            new_page.close()
    context.on("page", on_new_page)

    print("Opening:", url)

    safe_goto(main_page, url)

    # 等待加载
    time.sleep(1)
    return pw, context, main_page


def safe_goto(page, url, retry=3):
    for i in range(retry):
        try:
            with GOTO_SEM:
                page.goto(url, timeout=90000, wait_until="domcontentloaded")
            return
        except Exception as e:
            if i == retry - 1:
                raise
            time.sleep(1.5)
    time.sleep(1)
