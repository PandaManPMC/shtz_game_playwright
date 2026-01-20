import math
import queue
from datetime import datetime
import time
import numpy as np

import func
import gamelib
import my_chromium
import my_data
import shanhetuzhiv2_rc
import shtz_tool

is_run_shuatu = False
run_shuatu_task_queue = queue.Queue()


# 刷图每轮必做的
def shuatu_bizuo_by_round(page, user_name, start_shuatu_time=0, shuatu_count=0):
    try:
        # 崩溃检查
        shtz_tool.bengkui_refresh(page, user_name)
        # 星宿秘境
        # shanhetuzhiv2_rc.goto_xing_xiu_mi_jing_by_auto_time(page, user_name)
        # # 太初活动期间 去太初
        # shtz_tool.goto_taichu(page, user_name)
        # # 神界秘境副本
        # shanhetuzhiv2_rc.goto_shen_jie_mi_jing_by_auto_time(page, user_name)
        # # 崩溃检查
        # shtz_tool.bengkui_refresh(page)
        # # 神界之巅
        # shanhetuzhiv2_rc.goto_shen_jie_zhi_dian(page, user_name)
        # # 神界战场
        # shanhetuzhiv2_rc.goto_shen_jie_zhan_chang_by_auto_time(page, user_name)
        # # 3v3
        # shtz_tool.goto_3v3(page, user_name)
        # # 虚空
        # shtz_tool.goto_xu_kong(page, user_name)
        # # 打降魔
        # shanhetuzhiv2_rc.goto_xiangmo_by_PM(page, user_name)
        # # 仙殿
        # shtz_tool.goto_xian_dian(page, user_name)
        # # 仙王赛
        # shtz_tool.goto_xian_wang(page, user_name)
        # # 阵营战
        # shtz_tool.goto_zheng_ying_zhan(page)
        # # 魔族
        # shtz_tool.goto_mo_zu_ru_qin_by_auto_time(page)
    except Exception as e:
        gamelib.log3.logger.error(e)


def shuatu_qietu(page, user_name, current_floor, wheel_count, tiao_zhan_boss_position, jinruditu_position_arr):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 点击挑战boss
    page.mouse.click(tiao_zhan_boss_position[0], tiao_zhan_boss_position[1])
    time.sleep(1)
    # 如果要确保点击了，可以查找 tiaozhanboss_boss.png

    # 滚动换图 #layaCanvas
    for i in np.arange(0, wheel_count, 0.75):
        page.mouse.move(W * 0.3, H * 0.355)
        time.sleep(0.01)
        page.mouse.wheel(0, -1)
        time.sleep(0.01)
    time.sleep(1)

    # 点击选图
    page.mouse.click(W * 0.3, H * 0.355)
    time.sleep(0.8)

    # 关闭仙玉弹窗
    shtz_tool.close_xianyu_dialog(page, user_name)

    # 点击相对位置，进入地图
    jinruditu_position = jinruditu_position_arr[current_floor]
    page.mouse.click(jinruditu_position[0], jinruditu_position[1])
    time.sleep(1)


# run_shuatu 随机刷图  【floor_:int = 4 时会换层刷】
def run_shuatu(user_name: str, pwd: str, first_map_: int, last_map_: int, suiji_time_: int, floor_:int):
    user = [user_name, pwd]
    global is_run_shuatu

    game_url = my_data.get_game_url(user_name)
    # 小海 = samxu11

    pw, context, page = my_chromium.open_chrome(game_url, user_name)
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    shtz_tool.bengkui_refresh(page)
    # 是否需要登录
    need_login = shtz_tool.need_login(page, user)
    if need_login is not None:
        # 需要登录
        shtz_tool.login_html(page, user)
        time.sleep(12)
    else:
        time.sleep(5)

    for i in range(30):
        if shtz_tool.find_huicheng(page) is None:
            time.sleep(1)
            continue
        page.keyboard.press("z")
        time.sleep(0.5)
        break

    # 回城
    shtz_tool.huicheng_ok(page)

    shtz_tool.close_right_dialog(page)

    # 寻找 调整boss坐标 寻找随机的坐标
    tiao_zhan_boss_position, suiji_posotion = shtz_tool.get_shuatu_init_position(page)
    print(f'{tiao_zhan_boss_position} {suiji_posotion}')
    if tiao_zhan_boss_position is None or suiji_posotion is None:
        gamelib.log3.logger.error(f'{user_name} 未找到挑战boss 和随机的位置')
        return False

    # 关闭仙王窗口
    shtz_tool.close_ai_guoqi(page, user_name)
    shtz_tool.close_xianwang(page)
    time.sleep(0.5)

    shtz_tool.say_ben_di(page, f'开始刷怪时间{func.get_now_hh_mm()}。', user_name)

    # 砍树卖钻石
    shtz_tool.shoumai_shenshu(page)
    time.sleep(0.5)

    # 开启自动转生材料回收
    shtz_tool.auto_huishou_zhuangshengcailiao(page, True)

    # 进入地图的按钮 相对视图的 百分比位置，W * [0], H * [1]
    jinruditu_position_arr = [[W * 0.4433, H * 0.6324], [W * 0.4433, H * 0.7036], [W * 0.4433, H * 0.7727]]

    # 当前层数
    current_floor_index = 0
    floor_array = [0, 1, 2]
    if 1 == floor_:
        floor_array = [0]
    elif 2 == floor_:
        floor_array = [1]
    elif 3 == floor_:
        floor_array = [2]
    elif 4 == floor_:
        floor_array = [0, 1, 2]
    else:
        floor_array = [1, 2]
    print(f'楼层={floor_array}')
    # 当前刷图数量
    current_shuatu_count = 0

    # 第一张图
    first_map_count = 13
    if 0 != first_map_:
        first_map_count = first_map_
    # 最后一张图
    last_map_count = 5
    if 0 != last_map_:
        last_map_count = last_map_

    # 图数量
    map_count = first_map_count - last_map_count

    # 滚轮步长
    wheel_step = 1
    first_map_count = first_map_count * wheel_step
    last_map_count = last_map_count * wheel_step

    print(f'map_count={map_count} first_map_count={first_map_count} last_map_count={last_map_count}')

    # 当前层数
    current_map = first_map_count
    current_wheel_step = wheel_step

    # 随机次数
    suiji_max_count = 3
    # 随机等待时间
    suiji_time = 5
    if 0 != suiji_time_:
        suiji_time = suiji_time_

    # 轮 开始时间 秒
    round_timestamp_seconds = int(time.time())
    # 开始时间
    start_shuatu_time = int(time.time())

    # 开始刷图
    while is_run_shuatu:
        if current_floor_index >= len(floor_array):
            current_floor_index = 0

        current_shuatu_count += 1

        # 切图
        print(f'{user_name} 第{current_shuatu_count}次,切图 current_map={current_map} math.ceil({math.ceil(current_map)}) current_floor_index={current_floor_index} current_shuatu_count={current_shuatu_count} map_count={map_count}')
        shuatu_qietu(page, user_name, floor_array[current_floor_index], current_map, tiao_zhan_boss_position, jinruditu_position_arr)

        # 随机
        for i in range(suiji_max_count):
            for j in range(suiji_time):
                time.sleep(1)
                clip = {"x": W * 0.22, "y": H * 0.15, "width": W * 0.5, "height": H * 0.5}
                position = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/dangqianguihsu.png", clip['x'], clip['y'], 0.89, False)
                if position is not None:
                    # 如果是在打 boss，则多休眠 ? s，确保boss打死
                    if first_map_ - last_map_ > 10:
                        # 刷的图超过10张，说明是大范围刷经验
                        time.sleep(4)
                    else:
                        # 小范围刷精确图
                        time.sleep(6)
                    page.mouse.click(suiji_posotion[0], suiji_posotion[1])
            page.mouse.click(suiji_posotion[0], suiji_posotion[1])
            if not is_run_shuatu:
                break

        if not is_run_shuatu:
            break
        # 离线检查
        if shtz_tool.is_offline(page, user_name):
            break

        # 刷图每轮必做
        shuatu_bizuo_by_round(page, user_name, start_shuatu_time, current_shuatu_count)

        # 每完成一轮，强制刷新
        # current_wheel_step = current_wheel_step * 0.98
        current_map -= current_wheel_step
        if current_shuatu_count % map_count == 0:
            current_wheel_step = wheel_step
            current_map = first_map_count
            current_floor_index += 1

        if 0 != current_shuatu_count and current_shuatu_count % (map_count*4) == 0:
            # 离线检查
            if shtz_tool.is_offline(page, user_name):
                break
            # 必定刷新一次
            page.evaluate("window.location.href = window.location.href")
            time.sleep(5)
            for i in range(20):
                if shtz_tool.find_huicheng(page) is None:
                    time.sleep(1)
                    continue

                # 关闭仙王窗口
                shtz_tool.close_ai_guoqi(page, user_name)
                shtz_tool.close_xianwang(page)
                page.keyboard.press("z")
                time.sleep(1)
                break

        # 达到一定时间，必刷一波日常
        dif_time = int(time.time()) - round_timestamp_seconds
        print(f'{user_name} 挂机 {dif_time} 秒')
        if dif_time > 7320:
            gamelib.log3.logger.info(f'{user_name} 挂机时间到了，刷一波日常{round_timestamp_seconds} - {int(time.time())}')
            if shanhetuzhiv2_rc.shua_richang_by_shuatu(page, user_name):
                shtz_tool.say_ben_di(page, f'打副本时间{func.get_now_hh_mm()}。', user_name)
                round_timestamp_seconds = int(time.time())

    print(f'{user_name} 停止刷图')
    # 循环打断时，浏览器关闭
    try:
        while True:
            task = run_shuatu_task_queue.get()
            if task == "screenshot":
                now = datetime.now().strftime("%Y%m%d%H%M%S")
                print(now)
                page.screenshot(path=f"./screenshot/{now}.png")
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("Exit.")
    print("close")
    if context is not None:
        context.close()
        pw.stop()


