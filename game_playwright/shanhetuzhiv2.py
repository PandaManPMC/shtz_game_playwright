import queue
from datetime import datetime
import time

import my_chromium
import my_data
import shtz_tool

SIGNUP_URL = "https://my.37.com/register.html"
WIGHT = 1280
HEIGHT = 720

is_run_chrome = False
chrome_task_queue = queue.Queue()


def run_chrome(url: str, user_name: str):
    if "" == url:
        url = my_data.get_game_url(user_name)

    user = [user_name, 'niuzige11']
    if '' == user_name:
        user_name = 'niuzige23'

    print(f'run_chrome {user_name}')

    # global is_run_auto_deal
    # is_run_auto_deal = True
    # auto_deal(user[0], user[1])
    # page = None
    # context = None

    global is_run_chrome
    pw, context, page = my_chromium.open_chrome(url, user_name)
    time.sleep(5)

    for i in range(10):
        if shtz_tool.find_huicheng(page) is not None:
            time.sleep(0.5)
            break
        time.sleep(1)

    # 领取离线
    # shtz_tool.lingqu_lixian(page, user)

    shtz_tool.huicheng_ok(page)
    time.sleep(5)

    # 测试超级屏蔽
    # shtz_tool.chaoji_pingbi(page)

    try:
        while is_run_chrome:
            task = chrome_task_queue.get()
            if task == "screenshot":
                now = datetime.now().strftime("%Y%m%d%H%M%S")
                print(now)
                page.screenshot(path=f"./screenshot/{now}.png")
            if task == 'test':
                print('test')
                shtz_tool.find_ditu(page, "./img/ditu_tianqicheng.png")
                # clip = func.get_clip_smart(page, 0.2, 0.2, 0.48, 0.6)
                # location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/lijichuangdai.png", clip['x'],
                #                                           clip['y'], 0.9, True)
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("Exit.")
    print("close")
    if context is not None:
        context.close()
        pw.stop()


def chrome_screenshot():
    global is_run_chrome
    if is_run_chrome:
        chrome_task_queue.put("screenshot")


def chrome_test():
    global is_run_chrome
    if is_run_chrome:
        chrome_task_queue.put("test")


