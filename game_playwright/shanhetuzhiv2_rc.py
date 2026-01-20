import queue
from datetime import datetime
import time

import func
import gamelib
from gamelib import log3
import my_data
import shtz_tool
from gamelib.ExpireDict import ExpireDict

# 日常

location_kuafuzhanchang = None

is_run_richang = False
run_richang_task_queue = queue.Queue()


def run_shua_shengxiandahui(user_name: str, pwd: str):
    try:
        context, page = shtz_tool.login(user_name, pwd)
        for i in range(8):
            time.sleep(1)
            goto_sxdh(page, user_name)
            time.sleep(3)
    except Exception as e:
        print(e)
    print("close")


def run_shua_zhuangshuboss(user_name: str, pwd: str):
    try:
        context, page = shtz_tool.login(user_name, pwd)
        ji_arr = ['2600', '2700', '2800', '2900', '3000', '3100', '3200', '3300']
        for item in ji_arr:
            print(item)
            time.sleep(1)
            goto_zs_boss(page, item, user_name)
            time.sleep(3)
    except Exception as e:
        print(e)
    print("close")


# 刷日常（海域、遗迹、升仙大会、专属boss）
def run_shua_richang(user_name: str, pwd: str):
    try:
        shua_richang(user_name, pwd)
    except Exception as e:
        print(e)
    print("close")


def shua_richang(user_name: str, pwd: str):
    context, page = shtz_tool.login(user_name, pwd)
    shua_1bo_richang(page, user_name)


# 空闲时间段，清一波日常并且卖钻石
def shua_richang_by_shuatu(page, user_name):
    # 活动时间不去刷
    if func.is_now_in_range("18:55", "21:05"):
        print(f'{user_name} {func.get_now_hh_mm()} shua_richang_by_shuatu 不刷日常 活动密集时间 19:00 - 21:05')
        return False
    # 一天三次的太初
    if func.is_now_in_range("10:45", "11:05") or func.is_now_in_range("15:45", "16:05") or func.is_now_in_range("20:45", "21:05"):
        print(f'{user_name} {func.get_now_hh_mm()} shua_richang_by_shuatu 不刷日常 太初时间')
        return False
    if func.is_now_in_range("23:45", "00:15"):
        print(f'{user_name} {func.get_now_hh_mm()} shua_richang_by_shuatu 不刷日常 新一天')
        return False
    if (func.is_now_in_range("01:40", "01:55")
            or func.is_now_in_range("02:55", "03:10")
            or func.is_now_in_range("04:10", "04:25")
            or func.is_now_in_range("05:35", "05:40")
            or func.is_now_in_range("02:25", "02:35")
            or func.is_now_in_range("03:40", "03:45")):
        print(f'{user_name} {func.get_now_hh_mm()} shua_richang_by_shuatu 不刷日常 兽神、仙骑 时间')
        return False
    if func.is_now_in_range("06:10", "06:25"):
        print(f'{user_name} {func.get_now_hh_mm()} shua_richang_by_shuatu 不刷日常 星陨秘境 时间')
        return False
    if func.is_now_in_range("11:45", "12:25"):
        print(f'{user_name} {func.get_now_hh_mm()} shua_richang_by_shuatu 不刷日常 中午3v3时间')
        return False
    if func.is_now_in_range("11:03", "11:34"):
        print(f'{user_name} {func.get_now_hh_mm()} shua_richang_by_shuatu 不刷日常 神界秘境 仙界之巅 时间')
        return False
    if func.is_now_in_range("16:55", "17:15"):
        print(f'{user_name} {func.get_now_hh_mm()} shua_richang_by_shuatu 不刷日常 神界战场 时间')
        return False

    start_time = int(time.time())
    log3.console(f'{user_name} {func.get_now_hh_mm()} 刷一波日常 shua_richang_by_shuatu_AM')

    shtz_tool.huicheng_ok(page)

    page.keyboard.press("Escape")
    time.sleep(0.25)

    try:
        shtz_tool.close_right_dialog(page)

        # 专属 boss
        zs_boss_arr = my_data.get_zs_boss_arr(user_name)

        # 3次遗迹，1次海域，3次专属boss，3次升仙大会
        goto_yiji(page, user_name)
        goto_zs_boss(page, zs_boss_arr[0], user_name)
        goto_sxdh(page, user_name)
        goto_haiyu(page, user_name)

        goto_yiji(page, user_name)
        goto_zs_boss(page, zs_boss_arr[1], user_name)
        goto_sxdh(page, user_name)
        goto_zs_boss(page, zs_boss_arr[2], user_name)
        goto_sxdh(page, user_name)
        goto_zs_boss(page, zs_boss_arr[3], user_name)
        goto_sxdh(page, user_name)

        # 砍树卖钻石
        time.sleep(1)
        shtz_tool.shoumai_shenshu(page)
        time.sleep(1)

        # 扫荡锁妖塔
        sao_dang_suo_yao_ta(page, user_name)

        # 熔炼装备
        shtz_tool.rong_lian_zhuang_bei(page, user_name)
        # 合成装备
        shtz_tool.he_cheng_zhuang_bei(page, user_name, 30)

        goto_yiji(page, user_name)

        # 回城
        shtz_tool.huicheng_ok(page)
        time.sleep(1)

        # 合成装备
        shtz_tool.he_cheng_zhuang_bei(page, user_name, 10)
    except Exception as e:
        log3.console(e)
    print(f'{user_name} {func.get_now_hh_mm()} 刷日常耗时 {int(time.time()) - start_time} 秒')
    return True


def shua_1bo_richang(page, user_name):
    start_time = int(time.time())

    shtz_tool.close_ai_guoqi(page, user_name)
    shtz_tool.close_xianwang(page)

    goto_yiji(page, user_name)
    goto_haiyu(page, user_name)
    goto_sxdh(page, user_name)

    zs_boss_arr = my_data.get_zs_boss_arr(user_name)
    for inx in range(len(zs_boss_arr)):
        goto_yiji(page, user_name)
        goto_zs_boss(page, zs_boss_arr[inx], user_name)
        goto_sxdh(page, user_name)
        goto_sxdh(page, user_name)

    # 砍树卖钻石
    time.sleep(1)
    shtz_tool.shoumai_shenshu(page)
    time.sleep(1)
    print(f'{user_name} 完成刷一波日常 耗时 {int(time.time()) - start_time} 秒')


# 初始化 跨服战场 位置
def init_location_kuafuzhanchang(page):
    global location_kuafuzhanchang
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    if location_kuafuzhanchang is not None:
        return True

    # 跨服战场
    for i in range(5):
        shtz_tool.close_right_dialog(page)

        clip = {"x": W * 0.8, "y": H * 0.15, "width": W, "height": H * 0.4}
        location_kuafuzhanchang = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                                     "./img/kuafuzhanchang.png", clip['x'],
                                                                     clip['y'], 0.91, False)
        if location_kuafuzhanchang is None:
            time.sleep(1)
            continue
        break
    if location_kuafuzhanchang is None:
        return False
    return True


# 日常 0 次缓存
store_ri_chang_0_ci = ExpireDict(ttl_seconds=1800)


# 遗迹
def goto_yiji(page, user_name=''):
    if 1 == store_ri_chang_0_ci.get(f'yiji_{user_name}'):
        return False

    page.keyboard.press("Escape")
    time.sleep(0.19)

    init_location_kuafuzhanchang(page)
    global location_kuafuzhanchang

    if location_kuafuzhanchang is None:
        return False

    shtz_tool.huicheng_ok(page)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 跨服战场
    shtz_tool.close_right_dialog(page)
    page.mouse.click(location_kuafuzhanchang[0], location_kuafuzhanchang[1])
    time.sleep(2)

    # 还有次数吗
    clip = {"x": W * 0.2, "y": H * 0.25, "width": W * 0.5, "height": H * 0.75}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/kf_zcyj_none.png",
                                                  clip['x'], clip['y'], 0.98, False)
    if location is not None:
        print(f'{user_name} 遗迹 没次数了')
        store_ri_chang_0_ci.set(f'yiji_{user_name}', 1)
        return False

    # 遗迹
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/kf_zcyj.png",
                                                  clip['x'], clip['y'], 0.925, False)
    if location is None:
        return False
    page.mouse.click(location[0] + 10, location[1] - 25)
    time.sleep(2)

    # 挑战
    clip = {"x": W * 0.5, "y": H * 0.6, "width": W * 0.8, "height": H * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/kf_zcyj_tz.png",
                                                  clip['x'], clip['y'], 0.925, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    # 检测是否在挑战
    time.sleep(1)
    if shtz_tool.find_ditu(page, "./img/ditu_yiji.png") is None:
        return False

    for i in range(30):
        print(f'{user_name} 正在挑战遗迹 {i}')
        time.sleep(5)
        if shtz_tool.find_ditu(page, "./img/ditu_yiji.png") is not None:
            continue
        break

    shtz_tool.huicheng_ok(page)
    return True


# 海域
def goto_haiyu(page, user_name):
    if 1 == store_ri_chang_0_ci.get(f'haiyu_{user_name}'):
        return False

    page.keyboard.press("Escape")
    time.sleep(0.192)

    # 获得转数
    zhuang = my_data.get_zhuang(user_name)

    init_location_kuafuzhanchang(page)
    global location_kuafuzhanchang

    if location_kuafuzhanchang is None:
        return False

    shtz_tool.huicheng_ok(page)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 跨服战场
    shtz_tool.close_right_dialog(page)
    page.mouse.click(location_kuafuzhanchang[0], location_kuafuzhanchang[1])
    time.sleep(2)

    # 还有次数吗
    clip = {"x": W * 0.25, "y": H * 0.4, "width": W * 0.65, "height": H * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/kf_wjhy_none.png",
                                                  clip['x'], clip['y'], 0.98, False)
    if location is not None:
        print(f'{user_name} 海域 没次数了')
        store_ri_chang_0_ci.set(f'haiyu_{user_name}', 1)
        return False

    # 海域
    # location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/kf_wjhy.png",
    #                                               clip['x'], clip['y'], 0.93, False)
    # if location is None:
    #     return False
    # print(location)
    # page.mouse.click(location[0] + 20, location[1] - 30)
    # time.sleep(2)
    page.mouse.click(int(W * 0.4344), int(H * 0.6917))
    time.sleep(2)

    # 对应转数 zhuang
    is_ok = False
    if 0 != zhuang:
        for i in range(15):
            clip = {"x": W * 0.2, "y": H * 0.2, "width": W * 0.8, "height": H * 0.85}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                          f"./img/kf_wjhy_{zhuang}zhuang.png", clip['x'], clip['y'], 0.96,
                                                          False)
            if location is None:
                time.sleep(0.1)
                continue
            page.mouse.click(location[0]+1, location[1]-25)
            time.sleep(2)
            is_ok = True
            break

    if not is_ok:
        print(f'{user_name} 未找到对应转数海域，选择最左边')
        page.mouse.click(W * 0.3311, H * 0.48)
        time.sleep(1.5)
        # return False

    # 挑战
    clip = {"x": W * 0.5, "y": H * 0.6, "width": W * 0.8, "height": H * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/kf_wjhy_tz.png",
                                                  clip['x'], clip['y'], 0.925, False)
    if location is None:
        # 一键扫荡
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/kf_wjhy_yijiansaodang.png",
                                                      clip['x'], clip['y'], 0.925, False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(1)
            page.keyboard.press("Escape")
            time.sleep(0.1)
            return True
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    # 检测是否在挑战
    time.sleep(1)
    if shtz_tool.find_ditu(page, "./img/ditu_haiyu.png") is None:
        return False

    # 随机一次
    # location = shtz_tool.find_suiji(page)
    # if location is not None:
    #     page.mouse.click(location[0], location[1])
    #     time.sleep(0.15)
    page.keyboard.press("z")
    time.sleep(0.1)

    # 海域挑战 一段时间回城
    for i in range(18):
        print(f'{user_name} 正在挑战海域 {i}')
        time.sleep(10)
        if shtz_tool.find_ditu(page, "./img/ditu_haiyu.png") is None:
            break
        continue

    # 按回城
    shtz_tool.huicheng_ok(page)

    return True


# 升仙大会
def goto_sxdh(page, user_name):
    if 1 == store_ri_chang_0_ci.get(f'sxdh_{user_name}'):
        return False

    # 周日 晚上19点到23点59 不能打
    if datetime.now().weekday() == 6:
        if func.is_now_in_range("19:30", "23:59"):
            print(f'{user_name} 现在是 周日 晚上19点半后 不能参加升仙大会')
            return False

    page.keyboard.press("Escape")
    time.sleep(0.2)

    init_location_kuafuzhanchang(page)
    global location_kuafuzhanchang

    if location_kuafuzhanchang is None:
        return False

    page.keyboard.press("7")
    time.sleep(1.2)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 跨服战场
    shtz_tool.close_right_dialog(page)
    page.mouse.click(location_kuafuzhanchang[0], location_kuafuzhanchang[1])
    time.sleep(2)

    # 还有次数吗
    clip = {"x": W * 0.4, "y": H * 0.4, "width": W * 0.8, "height": H * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/kf_sxdh_none.png",
                                                  clip['x'], clip['y'], 0.982, False)
    if location is not None:
        print(f'{user_name} 升仙大会 没次数了')
        store_ri_chang_0_ci.set(f'sxdh_{user_name}', 1)
        return False

    # 升仙大会
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/kf_sxdh.png",
                                                  clip['x'], clip['y'], 0.935, False)
    if location is None:
        return False
    page.mouse.click(location[0]+10, location[1]-25)
    time.sleep(2)

    # 匹配对手
    clip = {"x": W * 0.3, "y": H * 0.3, "width": W * 0.8, "height": H * 0.8}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/kf_sxdh_pp.png",
                                                  clip['x'], clip['y'], 0.95, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    # 检测是否在擂台
    # is_leitai = False
    # for i in range(5):
    #     if shtz_tool.find_ditu(page, "./img/ditu_zhuangshu.png") is None:
    #         time.sleep(1)
    #         continue
    #     is_leitai = True

    # 检测领取奖励按钮
    for i in range(40):
        time.sleep(2)
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/kf_sxdh_lqjl.png", clip['x'], clip['y'], 0.95, False)
        if location is None:
            continue
        page.mouse.click(location[0], location[1])
        time.sleep(1)
        break

    # 关闭完成的窗口
    time.sleep(2)
    clip = {"x": W * 0.71, "y": H * 0.15, "width": W * 0.81, "height": H * 0.32}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                  "./img/sxdh_finish_close.png", clip['x'], clip['y'], 0.95, False)
    if location is not None:
        page.mouse.click(location[0], location[1])
        time.sleep(1)

    page.keyboard.press("z")
    time.sleep(1)
    return True


# 专属boss
def goto_zs_boss(page, jibie, user_name):
    if 1 == store_ri_chang_0_ci.get(f'zh_boss_{user_name}'):
        return False

    page.keyboard.press("Escape")
    time.sleep(0.149)

    # 寻找 调整boss坐标 寻找随机的坐标
    tiao_zhan_boss_position, suiji_posotion = shtz_tool.get_shuatu_init_position(page)
    print(f'{tiao_zhan_boss_position} {suiji_posotion}')
    if tiao_zhan_boss_position is None or suiji_posotion is None:
        gamelib.log3.logger.error(f'未找到挑战boss 和随机的位置')
        return False

    shtz_tool.huicheng_ok(page)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 挑战boss
    shtz_tool.close_right_dialog(page)
    page.mouse.click(tiao_zhan_boss_position[0], tiao_zhan_boss_position[1])
    time.sleep(1)

    # 专属
    shtz_tool.boss_fuhuo_dialog_close(page)

    clip = {"x": W * 0.55, "y": H * 0.1, "width": W * 0.95, "height": H * 0.5}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/zhuangshu.png",
                                                  clip['x'], clip['y'], 0.925, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1.5)

    # 还有次数吗
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip={"x": W * 0.5, "y": H * 0.5, "width": W * 0.75, "height": H * 0.8}), "./img/zhuangshu_tz_none.png",
                                                  clip['x'], clip['y'], 0.98, False)
    if location is not None:
        print(f'{user_name} 专属boss 没次数了')
        store_ri_chang_0_ci.set(f'zh_boss_{user_name}', 1)
        return False

    # 找对应等级的
    clip = {"x": W * 0.2, "y": H * 0.2, "width": W * 0.5, "height": H * 0.8}
    # 滚动换图 找图

    for i in range(50):
        page.mouse.move(W * 0.3, H * 0.355)
        time.sleep(0.01)

        page.mouse.wheel(0, -1)
        time.sleep(0.03)
        if i % 2 == 0:
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                          f"./img/zhuangshu_{jibie}.png", clip['x'], clip['y'], 0.96,
                                                          False)
            if location is None:
                continue
            page.mouse.click(location[0]+5, location[1]+5)
            time.sleep(1)
            break

    # 挑战按钮
    clip = {"x": W * 0.55, "y": H * 0.5, "width": W * 0.8, "height": H * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/zhuangshu_tz.png",
                                                  clip['x'], clip['y'], 0.925, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    # 确定按钮
    clip = {"x": W * 0.45, "y": H * 0.3, "width": W * 0.7, "height": H * 0.8}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                  "./img/zhuangshu_tz_ok.png", clip['x'], clip['y'], 0.925, False)
    if location is not None:
        page.mouse.click(location[0], location[1])
        time.sleep(2)

    # 检测是否在挑战
    time.sleep(1.5)
    if shtz_tool.find_ditu(page, "./img/ditu_zhuangshu.png") is None:
        return False

    for i in range(30):
        print(f'{user_name} 正在挑战专属boss {i}')
        time.sleep(5)
        if shtz_tool.find_ditu(page, "./img/ditu_zhuangshu.png") is not None:
            continue
        break

    return True


# 仙骑 0 次 缓存
store_xian_qi = ExpireDict(ttl_seconds=10800)


# 凌晨时段，去打仙骑
def goto_xianqi_by_AM(page, user_name):
    ####################  攒仙骑次数打5层，12月不打
    # month = datetime.now().month
    # if month == 12:
    #     print(f'{user_name} 当前 {month} 月，暂不打仙骑。')
    #     return False
    ####################

    if 'niuzige1' == user_name:
        if (not func.is_now_in_range("03:05", "03:10")
                and not func.is_now_in_range("04:20", "04:25")):
            print(f'{user_name} 不在自动仙骑时间 {func.get_now_str()}')
            return False
    elif 'samxu11' == user_name:
        if not func.is_now_in_range("05:35", "05:40"):
            print(f'{user_name} 不在自动仙骑时间 {func.get_now_str()}')
            return False
    elif '13831268047' == user_name:
        if not func.is_now_in_range("01:50", "01:55"):
            print(f'{user_name} 不在自动仙骑时间 {func.get_now_str()}')
            return False
    else:
        print(f'{user_name} 不支持自动打仙骑')
        return False

    if 1 == store_xian_qi.get(user_name):
        print(f'{user_name} 已经没有仙骑次数')
        return False

    shtz_tool.say_ben_di(page, f'仙骑时间{func.get_now_hh_mm()}')
    return goto_xianqi(page, user_name)


# 仙骑
def goto_xianqi(page, user_name):
    page.keyboard.press("Escape")
    time.sleep(0.1)

    init_location_kuafuzhanchang(page)
    global location_kuafuzhanchang

    if location_kuafuzhanchang is None:
        return False

    # 回城
    shtz_tool.huicheng_ok(page)

    for i in range(2):
        shtz_tool.close_xianwang(page)
        time.sleep(1)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 跨服战场
    shtz_tool.close_right_dialog(page)
    page.mouse.click(location_kuafuzhanchang[0], location_kuafuzhanchang[1])
    time.sleep(2)

    shtz_tool.close_right_dialog(page)

    # 仙骑
    clip = {"x": W * 0.65, "y": H * 0.4, "width": W * 0.8, "height": H * 0.7}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xianqi.png",
                                                  clip['x'], clip['y'], 0.945, False)
    if location is None:
        return False
    page.mouse.click(location[0]+5, location[1])
    time.sleep(2)

    # 还有次数吗
    clip = {"x": W * 0.63, "y": H * 0.7, "width": W * 0.73, "height": H * 0.83}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xianqi_0ci.png",
                                                  clip['x'], clip['y'], 0.981, False)
    if location is not None:
        print(f'{user_name} 仙骑 没次数了')
        store_xian_qi.set(user_name, 1)
        return False

    # 仙骑层数 xianqi_5ceng 5层
    clip = {"x": W * 0.35, "y": H * 0.25, "width": W * 0.65, "height": H * 0.65}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xianqi_5ceng.png",
                                                  clip['x'], clip['y'], 0.965, False)
    if location is None:
        print(f'{user_name} 仙骑 不是指定层数')
        return False

    # 前往挑战
    clip = {"x": W * 0.5, "y": H * 0.5, "width": W * 0.8, "height": H * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xianqi_tz.png",
                                                  clip['x'], clip['y'], 0.95, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(3)

    # 检测是否有归属
    # clip = {"x": W * 0.25, "y": H * 0.15, "width": W * 0.45, "height": H * 0.3}
    # location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xianqi_dangqianguishu.png",
    #                                               clip['x'], clip['y'], 0.93, False)
    # if location is None:
    #     page.keyboard.press("z")
    #     time.sleep(3)

    # 检测归属者是谁
    for i in range(10):
        clip = {"x": W * 0.85, "y": H * 0.4, "width": W, "height": H * 0.7}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/xianqi_bushiwodeguishu.png",
                                                      clip['x'], clip['y'], 0.95, False)
        if location is not None:
            # 归属是别人得，回城
            shtz_tool.huicheng_ok(page)
            return False
        time.sleep(0.5)

    # 不断检测当前归属，直至没有或者超时
    not_fin_count = 0
    for i in range(59):
        print(f'{user_name} 正在打仙骑 {i}')
        time.sleep(10)
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip={"x": W * 0.25, "y": H * 0.15, "width": W * 0.45, "height": H * 0.3}),
                                                      "./img/xianqi_dangqianguishu.png",
                                                      clip['x'], clip['y'], 0.91, False)
        if location is not None:
            not_fin_count = 0
            continue
        not_fin_count += 1
        # 4次没找到当前归属，说明没boss。一两次没找到，说不定是boss护盾导致的
        if not_fin_count >= 4:
            break
        if 0 == i:
            break

    print(f'{user_name} 打完仙骑 回城')
    for k in range(10):
        shtz_tool.huicheng_ok(page)
        time.sleep(3)
        if shtz_tool.find_tianqicheng(page) is not None:
            break
    return True


# 降魔 无次数缓存
store_xiang_mo = ExpireDict(ttl_seconds=12000)


# 在比较避险的时段，打降魔，不打完，因为降魔需要升级才能继续下一层，打一点次数掉，避免忘记打而爆满
def goto_xiangmo_by_PM(page, user_name):
    if 'niuzige1' != user_name and '13831268047' != user_name:
        print(f'{user_name} 不支持自动打降魔')
        return False
    if (not func.is_now_in_range("19:35", "19:37")
            and not func.is_now_in_range("19:45", "19:47")
            and not func.is_now_in_range("19:55", "19:57")
            and not func.is_now_in_range("20:20", "20:24")
            and not func.is_now_in_range("20:46", "20:50")):
        print(f'{user_name} 不在自动降魔时间 {func.get_now_str()}')
        return False

    if 1 == store_xiang_mo.get(user_name):
        print(f'{user_name} 已经没有 降魔 次数')
        return False
    # 最后两个时间段，强制打
    is_forced = False
    if (func.is_now_in_range("19:35", "19:37")
            or func.is_now_in_range("19:45", "19:47")
            or func.is_now_in_range("19:55", "19:57")
            or func.is_now_in_range("20:46", "20:50")):
        is_forced = True
    return goto_xiangmo(page, user_name, is_forced)


# 降魔
def goto_xiangmo(page, user_name, is_forced=False):
    page.keyboard.press("Escape")
    time.sleep(0.121)

    init_location_kuafuzhanchang(page)
    global location_kuafuzhanchang

    if location_kuafuzhanchang is None:
        return False

    # 回城
    shtz_tool.huicheng_ok(page)

    shtz_tool.close_xianwang(page)
    time.sleep(1)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    shtz_tool.close_right_dialog(page)

    # 跨服战场
    shtz_tool.close_right_dialog(page)
    page.mouse.click(location_kuafuzhanchang[0], location_kuafuzhanchang[1])
    time.sleep(2)

    shtz_tool.close_right_dialog(page)

    # 降魔
    clip = {"x": W * 0.65, "y": H * 0.39, "width": W * 0.8, "height": H * 0.7}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xiangmo.png", clip['x'], clip['y'], 0.946, False)
    if location is None:
        return False
    page.mouse.click(location[0]+5, location[1])
    time.sleep(2)

    # 还有次数吗
    clip = {"x": W * 0.63, "y": H * 0.7, "width": W * 0.73, "height": H * 0.83}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xiangmo_0ci.png",
                                                  clip['x'], clip['y'], 0.981, False)
    if location is not None:
        print(f'{user_name} 降魔 没次数了')
        store_xiang_mo.set(user_name, 1)
        return False

    # 已刷新 xiangmo_yishuaxin.png 这个图不能用，会有被boss服饰遮挡的问题，改用红点
    if not is_forced:
        clip = {"x": W * 0.43, "y": H * 0.33, "width": W * 0.55, "height": H * 0.61}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xiangmo_yishuaxin.png", clip['x'], clip['y'], 0.915, False)
        if location is None:
            print(f'{user_name} 降魔未刷新')
            return False

    # 前往挑战
    clip = {"x": W * 0.55, "y": H * 0.6, "width": W * 0.75, "height": H * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xiangmo_tz.png", clip['x'], clip['y'], 0.95, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(4)

    # 不断检测当前归属，直至没有或者超时
    for i in range(24):
        print(f'{user_name} 正在打降魔 {i}')
        time.sleep(10)

        # 在降魔地图 查询标识 xiangmo_ditu_flag
        shtz_tool.close_right_dialog(page)
        clip = {"x": W * 0.86, "y": H * 0.34, "width": W, "height": H * 0.49}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xiangmo_ditu_flag.png", clip['x'], clip['y'], 0.94, False)
        if location is not None:
            continue

        if shtz_tool.find_ditu(page, "./img/ditu_xiangmo.png") is not None:
            continue
        if 0 == i:
            return False
        break

    print(f'{user_name} 打完降魔 回城')
    shtz_tool.huicheng_ok(page)

    print(f'{user_name} 打完降魔 检查元神是否可升级')

    page.keyboard.press("Escape")
    time.sleep(0.2)

    # 按 N 打开武魂
    page.keyboard.press("n")
    time.sleep(2)

    # 找元神
    shtz_tool.close_right_dialog(page)

    clip = {"x": W * 0.7, "y": H * 0.3, "width": W * 0.8, "height": H * 0.69}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xiangmo_yuanshen.png", clip['x'], clip['y'], 0.95, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1.5)

    # 觉醒
    clip = {"x": W * 0.35, "y": H * 0.65, "width": W * 0.55, "height": H * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xiangmo_juexing.png", clip['x'], clip['y'], 0.95, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    page.keyboard.press("Escape")
    time.sleep(0.21)
    return True


# 兽神进入缓存
store_shou_shen = ExpireDict(ttl_seconds=600)


# 凌晨时段，去打兽神
def goto_shoushen_by_AM(page, user_name):
    is_kill_boss = True
    if 'niuzige1' == user_name:
        if (not func.is_now_in_range("01:50", "01:55")
                and not func.is_now_in_range("02:30", "02:35")
                and not func.is_now_in_range("03:43", "03:45")):
            print(f'{user_name} 不在自动兽神时间 {func.get_now_str()}')
            return False
        if func.is_now_in_range("03:43", "03:45"):
            is_kill_boss = False
    elif 'samxu11' == user_name:
        if (not func.is_now_in_range("03:05", "03:10")
                and not func.is_now_in_range("04:15", "04:20")):
            print(f'{user_name} 不在自动兽神时间 {func.get_now_str()}')
            return False
        if func.is_now_in_range("04:15", "04:20"):
            is_kill_boss = False
    elif '13831268047' == user_name:
        if (not func.is_now_in_range("03:05", "03:10")
                and not func.is_now_in_range("04:15", "04:20")
                and not func.is_now_in_range("05:25", "05:30")):
            print(f'{user_name} 不在自动兽神时间 {func.get_now_str()}')
            return False
        if func.is_now_in_range("05:25", "05:30"):
            is_kill_boss = False
    else:
        print(f'{user_name} 不支持自动打兽神')
        return False
    if 1 == store_shou_shen.get(user_name):
        print(f'{user_name} 刚打过兽神')
        return False
    shtz_tool.say_ben_di(page, f'兽神时间{func.get_now_hh_mm()}')
    return goto_shoushen(page, user_name, is_kill_boss)


# 兽神
def goto_shoushen(page, user_name, is_kill_boss=True):
    page.keyboard.press("Escape")
    time.sleep(0.11)

    init_location_kuafuzhanchang(page)
    global location_kuafuzhanchang

    if location_kuafuzhanchang is None:
        return False
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 回城
    shtz_tool.huicheng_ok(page)

    shtz_tool.close_xianwang(page)
    time.sleep(0.91)

    # 跨服战场
    shtz_tool.close_right_dialog(page)
    page.mouse.click(location_kuafuzhanchang[0], location_kuafuzhanchang[1])
    time.sleep(2)

    shtz_tool.close_right_dialog(page)

    # 兽神
    clip = {"x": W * 0.65, "y": H * 0.46, "width": W * 0.8, "height": H * 0.73}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/shoushen.png", clip['x'], clip['y'], 0.946, False)
    if location is None:
        return False
    page.mouse.click(location[0]+5, location[1])
    time.sleep(2)

    # 还有次数吗
    # clip = {"x": W * 0.58, "y": H * 0.6, "width": W * 0.72, "height": H * 0.7}
    # location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/shoushen_0ci.png",
    #                                               clip['x'], clip['y'], 0.981, False)
    # if location is not None:
    #     print(f'{user_name} 兽神 没次数了')
    #     return False

    # 前往挑战
    clip = {"x": W * 0.55, "y": H * 0.62, "width": W * 0.75, "height": H * 0.85}
    screenshot = page.screenshot(full_page=False, clip=clip)
    location = gamelib.find_pic.find_image_in_img(screenshot, "./img/shoushen_tz.png", clip['x'], clip['y'], 0.935, False)
    if location is None:
        location = gamelib.find_pic.find_image_in_img(screenshot,"./img/shoushen_caiji.png", clip['x'], clip['y'], 0.935, False)
        if location is None:
            return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    is_ok = False
    for i in range(100):
        if shtz_tool.find_ditu(page, "./img/ditu_shoushen.png") is not None:
            is_ok = True
            for _ in range(5):
                page.mouse.click(W*0.5, location[1]*0.53)
                time.sleep(0.1)
            page.keyboard.down("w")
            page.wait_for_timeout(0.1)
            page.keyboard.up("w")
            break
        time.sleep(0.1)
    time.sleep(1)

    is_auto = True
    if is_ok:
        # 找水晶 - 龙
        clip = {"x": W * 0.1, "y": 0, "width": W * 0.85, "height": H * 0.75}
        location = gamelib.find_pic.find_images_in_img(page.screenshot(full_page=False, clip=clip),
                                                      ["./img/shoushen_longlingshuijing.png", "./img/shoushen_longlingshuijing2.png", "./img/shoushen_longlingshuijing3.png"], clip['x'], clip['y'], 0.93, False)
        if location is not None:
            page.mouse.click(location[0]+5, location[1]+5)
            time.sleep(13)
            is_auto = False
            page.mouse.click(W*0.5, H*0.5)
            time.sleep(0.5)

        # 水晶  凤
        for i in range(3):
            location = gamelib.find_pic.find_images_in_img(page.screenshot(full_page=False, clip=clip),
                                                          ["./img/shoushen_fengyingshuijing.png", "./img/shoushen_fengyingshuijing2.png", "./img/shoushen_fengyingshuijing3.png"], clip['x'], clip['y'], 0.93, False)
            if location is not None:
                page.mouse.click(location[0]+5, location[1]+5)
                time.sleep(13)
                is_auto = False
                page.mouse.click(W * 0.5, H * 0.5)
                time.sleep(0.5)

    if is_kill_boss:
        # 不只采水晶，还打boss
        if is_auto:
            page.keyboard.press("z")
            time.sleep(10)

        # 不断检测当前归属，直至没有或者超时
        for i in range(36):
            print(f'{user_name} 正在打兽神')
            time.sleep(10)
            if shtz_tool.find_ditu(page, "./img/ditu_shoushen.png") is not None:
                # 查询归属
                clip = {"x": W * 0.28, "y": H * 0.12, "width": W * 0.45, "height": H * 0.29}
                location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                              "./img/shoushen_dangqianguishu.png", clip['x'], clip['y'], 0.956, False)
                if location is None:
                    page.keyboard.press("z")
                continue
            if 0 == i:
                return False
            break

    print(f'{user_name} 打完兽神 回城 is_kill_boss={is_kill_boss}')
    for i in range(15):
        shtz_tool.huicheng_ok(page)
        time.sleep(1)
        if shtz_tool.find_tianqicheng(page) is not None:
            break
        continue

    store_shou_shen.set(user_name, 1)
    return True


# 神界战场
store_shen_jie_zhan_chang = ExpireDict(ttl_seconds=1800)


def goto_shen_jie_zhan_chang_by_auto_time(page, user_name):
    if not func.is_now_in_range("17:00", "17:15"):
        return False
    if 1 == store_shen_jie_zhan_chang.get(user_name):
        print(f'{user_name} 神界战场已存在 0 次缓存')
        return False
    shtz_tool.say_ben_di(page, f'神界战场{func.get_now_hh_mm()}')
    return goto_shen_jie_zhan_chang(page, user_name)


# 神界战场 最多占用 60 分钟
def goto_shen_jie_zhan_chang(page, user_name):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    page.keyboard.press("Escape")
    time.sleep(0.101)

    shtz_tool.close_xianwang(page)
    shtz_tool.huicheng_ok(page)
    shtz_tool.close_right_dialog(page)

    # 打开大千世界
    clip = {"x": W * 0.87, "y": H * 0.15, "width": W, "height": H * 0.47}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/daqianshijie.png", clip['x'], clip['y'], 0.915, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(2)

    # 神界大陆
    page.mouse.click(W*0.4883, H*0.6042)
    time.sleep(1.5)

    # 神界战场
    shtz_tool.close_right_dialog(page)
    # clip = {"x": W * 0.21, "y": H * 0.18, "width": W*0.4, "height": H * 0.315}
    # location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/sjzc_select.png", clip['x'], clip['y'], 0.93, False)
    # if location is None:
    #     return False
    # page.mouse.click(location[0], location[1])
    # time.sleep(1.5)
    page.mouse.click(W*0.2562, H*0.2694)
    time.sleep(1.5)

    # 次数判断
    clip = {"x": W * 0.53, "y": H * 0.6, "width": W*0.71, "height": H * 0.72}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/sjzc_0ci.png", clip['x'], clip['y'], 0.98, False)
    if location is not None:
        print(f'{user_name} 神界战场 没体力了')
        store_shen_jie_zhan_chang.set(user_name, 1)
        return False

    # 挑战
    clip = {"x": W * 0.5, "y": H * 0.55, "width": W*0.69, "height": H * 0.721}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/sjzc_tz.png", clip['x'], clip['y'], 0.925, False)
    if location is None:
        return False
    print(f'{user_name} 挑战神界战场')
    page.mouse.click(location[0], location[1])
    time.sleep(1.5)

    # 循环检测副本是否完成
    find_count = 0
    for i in range(720):
        time.sleep(5.01)
        print(f'{user_name} 正在神界战场 {i}')
        # 地图检测
        shtz_tool.close_right_dialog(page)
        clip = {"x": W * 0.85, "y": H * 0.35, "width": W, "height": H * 0.47}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/sjzc_flag.png", clip['x'], clip['y'], 0.91, False)
        if location is None:
            find_count += 1
            if find_count >= 3:
                break
        else:
            find_count = 0
        # 完成检测
        clip = {"x": W * 0.86, "y": H * 0.49, "width": W, "height": H * 0.61}
        location = gamelib.find_pic.find_images_in_img(page.screenshot(full_page=False, clip=clip), ["./img/sjzc_finish.png", "./img/sjzc_finish2.png"], clip['x'], clip['y'], 0.93, False)
        if location is not None:
            # 完成
            print(f'{user_name} 神界战场完成')
            break

    # 回城
    for i in range(100):
        shtz_tool.huicheng_ok(page)
        time.sleep(1.03)
        shtz_tool.close_right_dialog(page)
        clip = {"x": W * 0.85, "y": H * 0.35, "width": W, "height": H * 0.471}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/sjzc_flag.png", clip['x'], clip['y'], 0.935, False)
        if location is None:
            break
    return True


# 神界秘境 0 次缓存
store_shen_jie_mi_jing = ExpireDict(ttl_seconds=6000)


# 自动神界秘境的时间段
def goto_shen_jie_mi_jing_by_auto_time(page, user_name):
    # if not func.is_now_in_range("21:15", "21:25"):
    if not func.is_now_in_range("11:03", "11:13"):
        return False
    if 1 == store_shen_jie_mi_jing.get(user_name):
        print(f'{user_name} 神界秘境已存在 0 次缓存')
        return False
    shtz_tool.say_ben_di(page, f'神界秘境{func.get_now_hh_mm()}')
    return goto_shen_jie_mi_jing(page, user_name)


# 神界秘境
def goto_shen_jie_mi_jing(page, user_name):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    page.keyboard.press("Escape")
    time.sleep(0.101)

    page.keyboard.press("7")
    time.sleep(1.21)
    shtz_tool.close_xianwang(page)

    # 打开大千世界
    shtz_tool.close_right_dialog(page)
    clip = {"x": W * 0.869, "y": H * 0.15, "width": W, "height": H * 0.47}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/daqianshijie.png", clip['x'], clip['y'], 0.916, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(2)

    # 神界大陆
    page.mouse.click(W*0.4883, H*0.6042)
    time.sleep(1.5)

    # 神界秘境
    shtz_tool.close_right_dialog(page)
    clip = {"x": W * 0.71, "y": H * 0.28, "width": W*0.81, "height": H * 0.5}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/shenjiemijing.png", clip['x'], clip['y'], 0.94, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1.5)

    # 次数判断
    clip = {"x": W * 0.46, "y": H * 0.7, "width": W*0.61, "height": H * 0.83}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/shenjiemijing_0ci.png", clip['x'], clip['y'], 0.98, False)
    if location is not None:
        print(f'{user_name} 神界秘境 没次数了')
        store_shen_jie_mi_jing.set(user_name, 1)
        return False

    # 挑战
    clip = {"x": W * 0.46, "y": H * 0.7, "width": W*0.61, "height": H * 0.835}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/shenjiemijing_tz.png", clip['x'], clip['y'], 0.925, False)
    if location is None:
        return False
    print(f'{user_name} 挑战神界秘境')
    page.mouse.click(location[0], location[1])
    time.sleep(1.5)

    # 循环检测副本是否完成
    find_count = 0
    for i in range(180):
        time.sleep(5.01)
        print(f'{user_name} 正在神界秘境 {i}')
        # 地图检测
        shtz_tool.close_right_dialog(page)
        clip = {"x": W * 0.85, "y": H * 0.35, "width": W, "height": H * 0.47}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/shenjiemijing_flag.png", clip['x'], clip['y'], 0.935, False)
        if location is None:
            find_count += 1
            if find_count >= 3:
                break
        else:
            find_count = 0
        # 完成检测
        clip = {"x": W * 0.86, "y": H * 0.41, "width": W, "height": H * 0.52}
        location = gamelib.find_pic.find_images_in_img(page.screenshot(full_page=False, clip=clip), ["./img/shenjiemijing_finish1.png", "./img/shenjiemijing_finish2.png"], clip['x'], clip['y'], 0.93, False)
        if location is not None:
            # 完成
            print(f'{user_name} 神界秘境完成')
            break

    for i in range(60):
        # 回城
        shtz_tool.huicheng_ok(page)
        time.sleep(2)
        clip = {"x": W * 0.85, "y": H * 0.35, "width": W, "height": H * 0.47}
        shtz_tool.close_right_dialog(page)
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/shenjiemijing_flag.png", clip['x'], clip['y'], 0.935, False)
        if location is None:
            break
    return True


# 神界之巅
def goto_shen_jie_zhi_dian(page, user_name):
    if not func.is_now_in_range("11:28", "11:34"):
        print(f'{user_name} 不在神界之巅时间 {func.get_now_str()}')
        return False
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    page.keyboard.press("Escape")
    time.sleep(0.1)

    shtz_tool.huicheng_ok(page)
    time.sleep(1)

    shtz_tool.close_xianwang(page)

    shtz_tool.say_ben_di(page, f'神界之巅时间{func.get_now_hh_mm()}')

    for i in range(600):
        time.sleep(2)
        # 找地图，是不是在世界之巅
        shtz_tool.close_right_dialog(page)
        clip = {"x": W * 0.8, "y": H * 0.35, "width": W, "height": H * 0.5}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/sjzd_flag.png", clip['x'], clip['y'], 0.91, False)
        if location is not None:
            # 世界之巅不能安全复活，安全复活boss死了会没有奖励
            clip = {"x": W * 0.48, "y": H * 0.5, "width": W * 0.63, "height": H * 0.68}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                          "./img/sjzd_yuandifuhuo.png", clip['x'], clip['y'], 0.93,
                                                          False)
            if location is not None:
                # 原地复活，按z
                page.mouse.click(location[0], location[1])
                time.sleep(0.5)
                page.keyboard.press("z")

            # 找返回主城。出现返回主城表示打完了
            clip = {"x": W * 0.4, "y": H * 0.49, "width": W * 0.58, "height": H * 0.76}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                          "./img/sjzd_fanhuizhucheng.png", clip['x'], clip['y'],
                                                          0.91, False)
            if location is None:
                time.sleep(1)
                continue
            # 找到 返回主城，已打完
            page.mouse.click(location[0], location[1])
            time.sleep(1)
            break

        # 重新找进入地图
        page.keyboard.press("Escape")
        time.sleep(0.102)
        shtz_tool.close_right_dialog(page)

        # 不在世界之巅地图 找进行中
        shtz_tool.close_right_dialog(page)
        clip = {"x": W * 0.72, "y": H * 0.1, "width": W * 0.95, "height": H * 0.4}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/sjzd_jinxingzhon.png", clip['x'], clip['y'], 0.9,
                                                      False)
        if location is None:
            continue
        page.mouse.click(location[0], location[1])
        time.sleep(1.5)

        # 未刷新检测
        if func.is_now_after(11, 33):
            # 这个时间段，还是未刷新，那就是已经打完，可以结束了
            clip = {"x": W * 0.55, "y": H * 0.61, "width": W * 0.72, "height": H * 0.77}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                          "./img/sjzd_weishuaxin.png", clip['x'], clip['y'],
                                                          0.971, False)
            if location is not None:
                print(f'{user_name} 神界之巅 检查到未刷新 已完成')
                break

        # 找前往挑战
        clip = {"x": W * 0.55, "y": H * 0.63, "width": W * 0.72, "height": H * 0.83}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/sjzd_qianwangtiaozhan.png", clip['x'], clip['y'],
                                                      0.9, False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(1)
            # 切换和平模式
            for k in range(3):
                shtz_tool.pk_moshi_he_ping(page, user_name)
                time.sleep(1)
        print(f'{user_name} 挑战神界之巅')
        continue

    # 回城
    shtz_tool.huicheng_ok(page)
    return True


# 自动星宿秘境时间
def goto_xing_xiu_mi_jing_by_auto_time(page, user_name):
    if not func.is_now_in_range("06:10", "06:22"):
        return False
    if 1 == store_shen_jie_mi_jing.get(user_name):
        print(f'{user_name} 神界秘境已存在 0 次缓存')
        return False
    shtz_tool.say_ben_di(page, f'星宿秘境{func.get_now_hh_mm()}')
    for k in range(12):
        goto_xing_xiu_mi_jing(page, user_name)
    return True


# 星宿秘境
def goto_xing_xiu_mi_jing(page, user_name):
    shtz_tool.huicheng_ok(page)
    page.keyboard.press("Escape")
    time.sleep(0.125)
    shtz_tool.close_xianwang(page)

    w = func.get_page_w(page)
    h = func.get_page_h(page)

    # 打开大千世界
    shtz_tool.close_right_dialog(page)
    clip = {"x": w * 0.869, "y": h * 0.15, "width": w, "height": h * 0.47}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/daqianshijie.png", clip['x'], clip['y'], 0.916, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(2)

    # 神界大陆
    page.mouse.click(w*0.4883, h*0.6042)
    time.sleep(1.5)

    # 神界战场
    page.mouse.click(w*0.254, h*0.2667)
    time.sleep(1.35)

    # 星宿秘境
    shtz_tool.close_right_dialog(page)
    clip = {"x": w * 0.71, "y": h * 0.28, "width": w*0.81, "height": h * 0.5}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/wu_hun_xxmj.png", clip['x'], clip['y'], 0.94, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1.5)

    # 体力判断
    # clip = {"x": W * 0.46, "y": H * 0.7, "width": W*0.61, "height": H * 0.83}
    # location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/shenjiemijing_0ci.png", clip['x'], clip['y'], 0.98, False)
    # if location is not None:
    #     print(f'{user_name} 神界秘境 没次数了')
    #     store_shen_jie_mi_jing.set(user_name, 1)
    #     return False

    # 挑战
    clip = {"x": w * 0.37, "y": h * 0.6, "width": w*0.58, "height": h * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/wu_hun_xxmj_tz.png", clip['x'], clip['y'], 0.925, False)
    if location is None:
        return False
    print(f'{user_name} 挑战星宿秘境')
    page.mouse.click(location[0], location[1])
    time.sleep(1.5)

    # 循环检测副本是否完成  flag_xxmj
    find_count = 0
    for i in range(30):
        time.sleep(5.01)
        print(f'{user_name} 正在星宿秘境 {i}')
        # 地图检测
        shtz_tool.close_right_dialog(page)
        clip = {"x": w * 0.85, "y": h * 0.35, "width": w, "height": h * 0.47}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/flag_xxmj.png", clip['x'], clip['y'], 0.935, False)
        if location is None:
            find_count += 1
            if find_count >= 3:
                break
        else:
            find_count = 0

    # 回城
    for i in range(15):
        shtz_tool.huicheng_ok(page)
        time.sleep(2)
        clip = {"x": w * 0.85, "y": h * 0.35, "width": w, "height": h * 0.47}
        shtz_tool.close_right_dialog(page)
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/flag_xxmj.png", clip['x'], clip['y'], 0.935, False)
        if location is None:
            break

    # 升级武魂，按 N 打开武魂
    page.keyboard.press("n")
    time.sleep(1.99)

    # 找星宿
    shtz_tool.close_right_dialog(page)

    clip = {"x": w * 0.7, "y": h * 0.3, "width": w * 0.8, "height": h * 0.75}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/wuhun_xingxiu.png", clip['x'], clip['y'], 0.95, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1.5)

    # 升阶1
    page.mouse.click(w * 0.61, h * 0.7528)
    time.sleep(0.3)

    # 升阶2,3
    for k in range(2):
        page.mouse.click(w * 0.4875, h * 0.4486)
        time.sleep(0.5)
        page.mouse.click(w * 0.61, h * 0.7528)
        time.sleep(0.3)

    page.keyboard.press("Escape")
    time.sleep(0.21)
    return True


# print(f'当前月份 {datetime.now().month}')


# 扫荡锁妖塔
def sao_dang_suo_yao_ta(page, user_name):
    print(f'{user_name} 扫荡锁妖塔')
    page.keyboard.press("Escape")
    time.sleep(0.12)

    # 打开专属
    # 寻找 调整boss坐标 寻找随机的坐标
    tiao_zhan_boss_position = shtz_tool.find_tiao_zhan_boss_position(page)
    if tiao_zhan_boss_position is None:
        gamelib.log3.logger.error(f'未找到挑战boss的位置')
        return False

    # 挑战boss
    shtz_tool.close_right_dialog(page)
    page.mouse.click(tiao_zhan_boss_position[0], tiao_zhan_boss_position[1])
    time.sleep(1)

    h = func.get_page_h(page)
    w = func.get_page_w(page)

    # 锁妖塔
    shtz_tool.close_right_dialog(page)
    clip = {"x": w * 0.55, "y": h * 0.1, "width": w * 0.95, "height": h * 0.5}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/suo_yao_ta.png",
                                                  clip['x'], clip['y'], 0.925, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1.25)

    # 滚轮到最底下
    for i in range(10):
        page.mouse.move(w * 0.293, h * 0.6125)
        time.sleep(0.01)
        for j in range(2):
            page.mouse.wheel(0, 1)
            time.sleep(0.015)

    for k in range(6):
        offset_y = k * 64
        page.mouse.click(w * 0.293, h * 0.7639 - offset_y)
        time.sleep(1.65)
        # 找可扫荡按钮
        clip = func.get_clip_smart(page, 0.44, 0.65, 0.65, 0.85)
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/suo_yao_ta_sao_dang.png",
                                                      clip['x'], clip['y'], 0.94, False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(0.25)
            page.mouse.click(location[0], location[1])
            time.sleep(0.25)

    page.keyboard.press("Escape")
    time.sleep(0.095)
    return True

