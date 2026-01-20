import time
from datetime import datetime, time as dt_time


def delay(page, second):
    # time.sleep(second)
    page.wait_for_timeout(second * 1000)


def get_page_w(page):
    viewport = page.viewport_size
    return viewport["width"]


def get_page_h(page):
    viewport = page.viewport_size
    return viewport["height"]


# 获取智能的截图区域 clip，取图宽高会减去 x y
def get_clip_smart(page, x_percent, y_percent, width_percent, height_percent):
    x = get_page_w(page) * x_percent
    y = get_page_h(page) * y_percent
    w = get_page_w(page) * width_percent - x
    h = get_page_h(page) * height_percent - y
    return {"x": x, "y": y, "width": w, "height": h}


def get_clip(page, x_percent, y_percent, width_percent, height_percent):
    return {"x": get_page_w(page) * x_percent,
            "y": get_page_h(page) * y_percent,
            "width": get_page_w(page) * width_percent,
            "height": get_page_h(page) * height_percent}


def get_now_hh_mm():
    return datetime.now().strftime("%H:%M")


# 当前时间 字符串
def get_now_str():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# 时间区间 支持字符串格式的区间（"09:30", "18:10"）
# 大于等于 t1 小于等于 t2
def is_now_in_range(t1, t2):
    now = datetime.now().time()
    # print(f'{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
    h1, m1 = map(int, t1.split(":"))
    h2, m2 = map(int, t2.split(":"))
    start = dt_time(h1, m1)
    end = dt_time(h2, m2)

    return start <= now <= end if start <= end else now >= start or now <= end


# if is_now_after(14, 30):   # 判断是否超过 14:30
#     print("当前时间已超过 14:30")
# else:
#     print("当前时间未超过 14:30")
def is_now_after(hour, minute):
    now = datetime.now().time()
    target = dt_time(hour, minute)
    return now > target


def smart_distance(value, target, max_sleep=5.0):
    """
    value: 当前数值
    target: 目标值
    max_sleep: 最长休眠秒数（当 value == 30）
        smart_distance(30, 35, 5)
    """
    distance = abs(value - target)
    sleep_time = max_sleep * (1 - min(distance / 30, 1))
    return sleep_time
