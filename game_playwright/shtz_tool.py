import datetime
import time

import func
import gamelib
import my_chromium
import my_data
from gamelib.ExpireDict import ExpireDict


# 打开 page 并去登录，返回 context, page
def open_page_and_login(user_name, pwd):
    user = [user_name, pwd]
    context, page = my_chromium.open_chrome(my_data.get_game_url(user_name), user_name)
    time.sleep(2.1)
    bengkui_refresh(page)
    # 是否需要登录
    if need_login(page, user_name) is not None:
        # 需要登录
        login_html(page, user)
        time.sleep(12)
    else:
        time.sleep(4)

    for i in range(20):
        bengkui_refresh(page)
        if find_huicheng(page) is None:
            time.sleep(1)
            continue
        page.keyboard.press("z")
        time.sleep(0.5)
        break
    bengkui_refresh(page)
    return context, page


def login_html(page, user):
    w = func.get_page_w(page)
    h = func.get_page_h(page)

    user_name, pwd = user[0], user[1]
    # 输入账号
    page.wait_for_selector("#username")
    page.fill("#username", user_name)

    # 输入密码
    page.wait_for_selector("#userpass")
    page.fill("#userpass", pwd)

    location = 1
    counter = 0
    while location is not None and counter < 10:
        try:
            clip = {"x": 100, "y": 100, "width": w, "height": h}
            screenshot_bytes = page.screenshot(full_page=False, clip=clip)
            location = gamelib.find_pic.find_image_in_img(screenshot_bytes, "./img/mashangdenglu.png", clip['x'], clip['y'], 0.9, False)
            if location is not None:
                # 点击登录按钮
                page.click("#toLog", force=True)
            time.sleep(3)
            counter += 1
        except Exception as e:
            print(e)
    gamelib.log3.logger.info(f'{user_name} 已成功登录')


def login(user_name: str, pwd: str):
    user = [user_name, pwd]
    game_url = my_data.get_game_url(user_name)

    context, page = my_chromium.open_chrome(game_url, user_name)

    bengkui_refresh(page)
    # 是否需要登录
    is_need_login = need_login(page, user)
    if is_need_login is not None:
        # 需要登录
        login_html(page, user)
        time.sleep(10)
    else:
        time.sleep(5)

    for i in range(20):
        if find_huicheng(page) is None:
            time.sleep(1)
            continue
        page.keyboard.press("z")
        time.sleep(0.5)
        break
    return context, page


def need_login(page, user):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    clip = {"x": 100, "y": 100, "width": W, "height": H}
    screenshot_bytes = page.screenshot(full_page=False, clip=clip)
    location = gamelib.find_pic.find_image_in_img(screenshot_bytes, "./img/mashangdenglu.png", clip['x'], clip['y'], 0.9, False)
    return location


# 查询地图
def find_ditu(page, img_path):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    clip = {"x": W*0.88, "y": H*0.01, "width": W, "height": H*0.12}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), img_path, clip['x'], clip['y'], 0.948, False)
    return location


# find_huicheng 寻找回城
def find_huicheng(page):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    clip = {"x": W//2, "y": H*0.7, "width": W*0.85, "height": H}
    screenshot_bytes = page.screenshot(full_page=False, clip=clip)
    location = gamelib.find_pic.find_image_in_img(screenshot_bytes, "./img/huicheng.png", clip['x'], clip['y'], 0.91, False)
    return location


def close_dialog_n1(page):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    clip = {"x": W*0.25, "y": H*0.1, "width": W*0.9, "height": H*0.7}
    screenshot_bytes = page.screenshot(full_page=False, clip=clip)
    location = gamelib.find_pic.find_image_in_img(screenshot_bytes, "./img/close_dialog_n1.png", clip['x'], clip['y'], 0.91, False)
    if location is None:
        return False
    return True


def find_tianqicheng(page):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    clip = {"x": W*0.8, "y": 0, "width": W, "height": H*0.2}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/ditu_tianqicheng.png", clip['x'], clip['y'], 0.935, False)
    return location


# test_screenshot 截图并输出文件
def test_screenshot(page, clip):
    now = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    page.screenshot(path=f"./screenshot/test_{now}.png", full_page=False, clip=clip)


# chaoji_pingbi 超级屏蔽
def chaoji_pingbi(page):
    page.keyboard.press("Escape")
    time.sleep(0.25)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 设置
    page.keyboard.press("v")
    time.sleep(2)

    # 滚轮到屏蔽
    page.mouse.move(W * 0.37, H * 0.4)
    time.sleep(0.1)
    for i in range(11):
        page.mouse.wheel(0, 1)
        time.sleep(0.01)

    # 超级屏蔽
    clip = {"x": W * 0.25, "y": H * 0.2, "width": W*0.75, "height": H * 0.75}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/shezhi_chaojipingbi.png", clip['x'], clip['y'], 0.93, False)
    if location is None:
        page.keyboard.press("Escape")
        time.sleep(0.1)
        return False
    page.mouse.click(location[0] + 2, location[1] + 2)
    time.sleep(0.5)
    # ESC 关掉
    page.keyboard.press("Escape")
    time.sleep(0.1)
    return True


# lijuanhuishou 礼卷回收
def lijuanhuishou(page):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    clip = {"x": W*0.15, "y": H*0.7, "width": W*0.5, "height": H}
    screenshot_bytes = page.screenshot(full_page=False, clip=clip)
    location = gamelib.find_pic.find_image_in_img(screenshot_bytes, "./img/lj_lujuan.png", clip['x'], clip['y'], 0.9, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)
    for i in range(5):
        clip = {"x": W * 0.15, "y": H * 0.15, "width": W * 0.8, "height": H*0.8}
        screenshot_bytes = page.screenshot(full_page=False, clip=clip)
        location = gamelib.find_pic.find_images_in_img(screenshot_bytes, ["./img/lj_lujuan_huishou.png", "./img/lj_lujuan_huishou2.png"], clip['x'], clip['y'], 0.9, False)
        if location is None:
            return False
        page.mouse.click(location[0], location[1])
        time.sleep(0.75)
        page.mouse.click(location[0], location[1])
        time.sleep(0.25)
    return True


# 关闭仙玉回收弹窗
def close_xianyu_dialog(page, user_name=''):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 取消
    clip = {"x": W * 0.4, "y": H * 0.57, "width": W * 0.5, "height": H * 0.67}
    cancel_location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/xianyu_dialog_cancel.png", clip['x'], clip['y'], 0.938, False)
    if cancel_location is None:
        return False
    # 弹窗
    clip = {"x": W * 0.4, "y": H * 0.5, "width": W * 0.6, "height": H * 0.61}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/xianyu_dialog_checkbox.png", clip['x'], clip['y'], 0.94, False)
    if location is not None:
        page.mouse.click(location[0]+1, location[1]+1)
        time.sleep(0.2)
    page.mouse.click(cancel_location[0], cancel_location[1])
    time.sleep(0.1)


# qi_tian_ling_qu 领取 7 天登录的奖励
def qi_tian_ling_qu(page, user_name=''):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 检查3小时收益 弹窗
    clip = {"x": W * 0.64, "y": 0.05*H, "width": W * 0.85, "height": H * 0.21}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/close_dialog_sanxiaoshishouyi.png", clip['x'], clip['y'], 0.92, False)
    if location is not None:
        page.mouse.click(location[0], location[1])
        time.sleep(1)

    # 开服狂欢
    clip = {"x": W * 0.5, "y": H * 0.05, "width": W * 0.9, "height": H * 0.4}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/kaifukuanghuan.png", clip['x'], clip['y'], 0.9, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    # 七天登录
    clip = {"x": W * 0.1, "y": H * 0.1, "width": W * 0.75, "height": H * 0.5}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/qitiandenglu.png", clip['x'], clip['y'], 0.9, False)
    if location is None:
        page.keyboard.press("Escape")
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(0.5)

    # 第一到第7天
    clip = {"x": W * 0.22, "y": H * 0.2, "width": W * 0.9, "height": H * 0.9}
    img_datas = page.screenshot(full_page=False, clip=clip)
    day = 0
    while day < 7:
        day += 1
        if my_data.is_use_qi_tian_ling_qu(user_name):
            # 普通号，第4和第7不领
            if day == 4 or day == 7:
                continue
        location = gamelib.find_pic.find_image_in_img(img_datas,
                                                      f"./img/qitiandenglu_di{day}tian.png", clip['x'], clip['y'], 0.94, False)
        if location is None:
            continue
        page.mouse.click(location[0], location[1])
        time.sleep(0.5)
        if my_data.is_use_qi_tian_ling_qu(user_name):
            page.mouse.click(W * 0.7633, H * 0.7208)
            time.sleep(0.1)

    page.keyboard.press("Escape")
    time.sleep(0.115)
    return True


# shoumai_shenshu 卖树得钻石
def shoumai_shenshu(page):
    page.keyboard.press("Escape")
    time.sleep(0.11)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 关闭底部弹窗 close_dialog_bottom_tip
    clip = {"x": W * 0.4, "y": H * 0.7, "width": W * 0.58, "height": H * 0.92}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/close_dialog_bottom_tip.png", clip['x'], clip['y'], 0.915, False)
    if location is not None:
        page.mouse.click(location[0]+1, location[1]+1)
        time.sleep(0.5)

    # 送钻石
    is_ok = False
    for i in range(3):
        clip = {"x": W * 0.2, "y": H * 0.6, "width": W * 0.5, "height": H * 0.95}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/shu_zuanshi.png", clip['x'], clip['y'], 0.9, False)
        if location is None:
            time.sleep(0.5)
            continue
        page.mouse.click(location[0], location[1])
        time.sleep(1)

        # 一键售卖
        for k in range(3):
            clip = {"x": W * 0.5, "y": H * 0.35, "width": W * 0.9, "height": H * 0.9}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/shu_yijianshoumai.png", clip['x'], clip['y'], 0.9, False)
            if location is None:
                time.sleep(0.5)
                continue
            page.mouse.click(location[0], location[1])
            time.sleep(0.5)
            is_ok = True
            break
        break

    if not is_ok:
        return False
    page.mouse.click(W*0.5, H*0.5)
    time.sleep(0.25)
    page.keyboard.press("Escape")
    time.sleep(0.145)
    return True


# 领取更新奖励
def gengxin_lingqujiangli(page):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    close_right_dialog(page)

    clip = {"x": W * 0.65, "y": H * 0.22, "width": W * 0.8, "height": H * 0.44}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/gengxin_lingqujiangli.png", clip['x'], clip['y'], 0.94, False)
    if location is None:
        return False
    page.mouse.click(location[0]+1, location[1]+1)
    time.sleep(0.25)
    # 关闭更新的窗口
    close_right_dialog(page)
    page.mouse.click(W * 0.7883, H*0.2903)
    # clip = {"x": W * 0.75, "y": H * 0.22, "width": W * 0.81, "height": H * 0.34}
    # location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/gengxin_lingqujiangli_close.png", clip['x'], clip['y'], 0.92, False)
    # if location is None:
    #     return False
    # page.mouse.click(location[0]+1, location[1]+1)
    time.sleep(0.25)
    return True


def lingqu_lixian(page, user):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    is_ling_qu = False
    for i in range(20):
        bengkui_refresh(page, user[0])

        # 新手礼包
        clip = func.get_clip_smart(page, 0.6, 0.3, 0.7, 0.45)
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/close_xin_shou_song.png", clip['x'], clip['y'],
                                                      0.925, False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(0.5)

        # 领取按钮
        clip = {"x": W*0.45, "y": H*0.3, "width": W*0.7, "height": H*0.9}
        screenshot_bytes = page.screenshot(full_page=False, clip=clip)
        location = gamelib.find_pic.find_image_in_img(screenshot_bytes, "./img/lingqu.png", clip['x'], clip['y'],
                                                      0.925, False)
        if location is not None:
            is_ling_qu = True
            for p in range(3):
                page.mouse.click(location[0], location[1])
                time.sleep(0.35)
            break
        time.sleep(1)

    # if is_ling_qu:
    #     # 尝试穿戴
    #     for k in range(2):
    #         time.sleep(0.1)
    #         page.mouse.click(W * 0.7227, H * 0.7111)

    # 回城
    huicheng_ok(page)
    time.sleep(1)

    for i in range(5):
        if find_tianqicheng(page) is None:
            huicheng_ok(page)
            time.sleep(1)
        else:
            print(f'{user[0]} 领取离线奖励并回城')
            page.keyboard.press("Escape")
            time.sleep(0.5)
            return is_ling_qu
    print(f'{user[0]} 领取离线奖励没有回城')
    page.keyboard.press("Escape")
    time.sleep(0.5)
    return is_ling_qu


# 捐献帮会
def juan_xian_banghui(page, user_name):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    print(f'{user_name} 捐献帮会')
    time.sleep(0.51)
    page.keyboard.press("Escape")
    time.sleep(0.55)

    # 按 G 打开帮会
    page.keyboard.press("g")
    time.sleep(2)

    # 捐献 1
    clip = {"x": W * 0.61, "y": H * 0.71, "width": W * 0.76, "height": H * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/bh_juanxian.png",
                                                  clip['x'], clip['y'], 0.91, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(0.5)

    # 捐献
    for i in range(7):
        # 还有捐献次数吗
        clip = {"x": W * 0.4, "y": H*0.54, "width": W * 0.5, "height": H * 0.68}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/bh_juanxian_wancheng.png", clip['x'], clip['y'], 0.982, False)
        if location is not None:
            print(f'{user_name} - {i} 没捐献次数了')
            break

        # 捐献 2
        clip = {"x": W * 0.38, "y": H*0.54, "width": W * 0.5, "height": H * 0.68}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/bh_juanxian_zuanshi.png", clip['x'], clip['y'], 0.91, False)
        if location is None:
            time.sleep(0.5)
            continue
        page.mouse.click(location[0], location[1])
        time.sleep(0.5)

        # 勾选不再提示
        clip = {"x": W * 0.4, "y": H*0.5, "width": W * 0.6, "height": H * 0.6}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/bh_bencizaixianbutishi.png", clip['x'], clip['y'], 0.94, False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(0.5)

        # 确定捐献
        clip = {"x": W * 0.48, "y": H*0.55, "width": W * 0.64, "height": H * 0.7}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/bh_juanxian_ok.png", clip['x'], clip['y'], 0.93, False)
        if location is None:
            time.sleep(0.5)
            continue
        page.mouse.click(location[0], location[1])
        time.sleep(0.5)

    page.keyboard.press("Escape")
    time.sleep(0.5)
    print(f'{user_name} 捐献完成')
    return True


# 帮会福利宝箱
def banghui_fuli_baoxiang(page, user_name):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    print(f'{user_name} 帮会福利宝箱')
    time.sleep(0.5)
    page.keyboard.press("Escape")
    time.sleep(0.5)

    # 按 G 打开帮会
    page.keyboard.press("g")
    time.sleep(1)

    close_right_dialog(page)
    time.sleep(0.5)

    # 商城
    clip = {"x": W * 0.7, "y": H * 0.25, "width": W * 0.8, "height": H * 0.55}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/bh_shangcheng.png",
                                                  clip['x'], clip['y'], 0.95, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    # 0次
    clip = {"x": W * 0.22, "y": H * 0.22, "width": W * 0.38, "height": H * 0.39}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/bh_shangcheng_0ci.png",
                                                  clip['x'], clip['y'], 0.981, False)
    if location is not None:
        print(f'{user_name} 已领取过帮会福利宝箱了')
        return False

    # 购买
    clip = {"x": W * 0.54, "y": H * 0.7, "width": W * 0.7, "height": H * 0.81}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/bh_shangcheng_buy.png",
                                                  clip['x'], clip['y'], 0.95, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(0.25)
    page.mouse.click(location[0], location[1])
    time.sleep(0.5)

    # 立即使用
    page.mouse.click(W*0.8244, H*0.7312)
    time.sleep(0.35)
    page.keyboard.press("Escape")
    time.sleep(0.5)
    return True


# bikan_zhuangsheng 必会打开检查转生
def bikan_zhuangsheng(page):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    page.keyboard.press("c")
    time.sleep(0.8)

    clip = {"x": W * 0.4, "y": H*0.1, "width": W * 0.85, "height": H * 0.9}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/zhuangsheng.png", clip['x'],
                                                  clip['y'], 0.85, False)
    if location is None:
        page.keyboard.press("Escape")
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(0.8)

    # 升级转生
    zhuangsheng_location = 1
    while zhuangsheng_location is not None:
        clip = {"x": W * 0.25, "y": H * 0.25, "width": W * 0.85, "height": H * 0.9}
        zhuangsheng_location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/zhuangshenganniu.png", clip['x'], clip['y'], 0.85, False)
        if zhuangsheng_location is not None:
            for i in range(13):
                page.mouse.click(zhuangsheng_location[0], zhuangsheng_location[1])
                time.sleep(0.5)

    clip = {"x": W * 0.25, "y": H * 0.25, "width": W * 0.85, "height": H * 0.9}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/lj_zhuangsheng_tupo.png", clip['x'], clip['y'], 0.85, False)
    if location is not None:
        page.mouse.click(location[0], location[1])
        time.sleep(0.5)
    page.keyboard.press("Escape")


# vip_jiangli_lingqu 领取 vip 奖励
def vip_jiangli_lingqu(page):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    clip = {"x": W * 0.5, "y": H * 0.4, "width": W, "height": H * 0.95}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/vip_qianwanglingqu.png", clip['x'], clip['y'],
                                                  0.9, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1.5)
    # 领取
    clip = {"x": W * 0.4, "y": H * 0.3, "width": W*0.9, "height": H * 0.9}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/vip_lingqujiangli.png", clip['x'],
                                                  clip['y'],
                                                  0.9, False)
    if location is None:
        page.keyboard.press("Escape")
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)
    page.keyboard.press("Escape")
    return True


# 关闭背包设置得弹窗
def close_bb_shezhi_dialog(page):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    clip = {"x": W * 0.25, "y": H * 0.2, "width": W * 0.75, "height": H * 0.75}
    for i in range(3):
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/bb_shezhi_close.png",clip['x'], clip['y'], 0.9, False)
        if location is None:
            time.sleep(0.3)
            continue
        page.mouse.click(location[0], location[1])
        time.sleep(0.1)
        return True
    return False


# 自动回收转生材料开关 auto=True 表示要开启自动回收，=False 表示要关闭
def auto_huishou_zhuangshengcailiao(page, auto=True):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 关闭所有弹窗
    for i in range(3):
        page.keyboard.press("Escape")
        time.sleep(0.1)

    close_right_dialog(page)

    # 打开背包
    page.keyboard.press("b")
    time.sleep(2)

    # 回收
    location = None
    for i in range(6):
        clip = {"x": W * 0.5, "y": H * 0.2, "width": W*0.9, "height": H * 0.8}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/bb_huishou.png", clip['x'], clip['y'],0.92, False)
        if location is not None:
            break
        time.sleep(1.9)
        continue

    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(2)

    # 回收设置
    clip = {"x": W * 0.2, "y": H * 0.4, "width": W * 0.7, "height": H * 0.9}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/bb_huishoushezhi.png",
                                                  clip['x'], clip['y'], 0.92, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(2)

    # 特殊回收
    clip = {"x": W * 0.25, "y": H * 0.2, "width": W * 0.75, "height": H * 0.75}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/bb_teshuhuishou.png",
                                                  clip['x'], clip['y'], 0.92, False)
    if location is None:
        page.keyboard.press("Escape")
        time.sleep(0.1)
        close_bb_shezhi_dialog(page)
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    # 转生材料 未 勾选自动回收
    clip = {"x": W * 0.25, "y": H * 0.3, "width": W * 0.75, "height": H * 0.75}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/bb_huishou_zhuanshengcailiao_un.png",
                                                  clip['x'], clip['y'], 0.96, False)

    # not auto 关闭转生材料自动回收逻辑
    if not auto:
        if location is not None:
            page.keyboard.press("Escape")
            time.sleep(0.1)
            close_bb_shezhi_dialog(page)
            time.sleep(0.1)
            return True
        # 勾选
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/bb_huishou_zhuanshengcailiao.png", clip['x'], clip['y'], 0.961, False)
        if location is None:
            page.keyboard.press("Escape")
            time.sleep(0.1)
            close_bb_shezhi_dialog(page)
            time.sleep(0.1)
            return False
        page.mouse.click(location[0] + 25, location[1] + 2)
        time.sleep(0.1)
        page.keyboard.press("Escape")
        time.sleep(0.5)
        close_bb_shezhi_dialog(page)
        time.sleep(1)
        return True

    # 开启自动回收转生材料逻辑
    if location is None:
        page.keyboard.press("Escape")
        time.sleep(0.1)
        close_bb_shezhi_dialog(page)
        time.sleep(0.1)
        return True

    page.mouse.click(location[0]+25, location[1]+3)
    time.sleep(0.1)

    # 检查是否勾选成功
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/bb_huishou_zhuanshengcailiao.png",
                                                  clip['x'], clip['y'], 0.96, False)
    if location is None:
        page.keyboard.press("Escape")
        time.sleep(0.1)
        close_bb_shezhi_dialog(page)
        time.sleep(0.1)
        return False

    page.keyboard.press("Escape")
    time.sleep(0.2)
    close_bb_shezhi_dialog(page)
    time.sleep(0.1)
    return True


# 太初战场 立即复活
def taichu_lijiefuhuo(page, user_name):
    w = func.get_page_w(page)
    h = func.get_page_h(page)
    clip = {"x": w * 0.38, "y": h * 0.45, "width": w*0.61, "height": h * 0.68}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/taichu_lijifuhuo.png", clip['x'], clip['y'], 0.933, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(0.5)
    return True


# 去太初，在太初活动期间会直接进太初
def goto_taichu(page, user_name=''):
    # 不在太初时间，直接返回
    if (not func.is_now_in_range("10:57", "11:03")
            and not func.is_now_in_range("15:57", "16:03")
            and not func.is_now_in_range("20:57", "21:03")):
        return False

    say_ben_di(page, f'太初时间{func.get_now_hh_mm()}')

    huicheng_ok(page)

    close_xianwang(page)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 在太初时间，进入太初
    for i in range(5):
        close_right_dialog(page)
        # 跨服战场
        clip = {"x": W * 0.801, "y": H * 0.15, "width": W, "height": H * 0.5}
        kua_fu_location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/kuafuzhanchang.png", clip['x'], clip['y'], 0.901, False)
        if kua_fu_location is None:
            time.sleep(1)
            continue
        page.mouse.click(kua_fu_location[0], kua_fu_location[1])
        time.sleep(1)

        # 太初战场
        clip = {"x": W * 0.25, "y": H * 0.2, "width": W*0.7, "height": H * 0.75}
        tai_chu_location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/kuafuzhanchang_taichuzhanchang.png", clip['x'], clip['y'], 0.901, False)
        if tai_chu_location is None:
            time.sleep(1)
            continue
        page.mouse.click(tai_chu_location[0]+3, tai_chu_location[1]+3)
        time.sleep(1)

        # 立即前往
        # clip = {"x": W * 0.25, "y": H * 0.2, "width": W*0.75, "height": H * 0.75}
        # location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/kuafuzhanchang_taichuzhanchang_qw.png", clip['x'], clip['y'], 0.9, False)
        # if location is None:
        #     time.sleep(1)
        #     continue
        # page.mouse.click(location[0], location[1])
        # time.sleep(1.5)
        page.mouse.click(W*0.491, H*0.5639)
        time.sleep(1.5)

        # 检查地图
        clip = {"x": W * 0.8, "y": 0, "width": W, "height": H * 0.25}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/ditu_taijizhanchang.png", clip['x'], clip['y'], 0.9, False)
        if location is None:
            time.sleep(1)
            continue

        # 切换模式 - 帮会
        pk_moshi_bang_hui(page, user_name)

        #if user_name == 'samxu11' or user_name == 'niuzige1' or user_name == '13831268047':
        if user_name != '':
            # 海总 去打 boss
            # 1.打开地图
            page.keyboard.press("m")
            time.sleep(1)
            # 2.去 boss 地点
            for k in range(25):
                page.mouse.click(W * 0.4062, H * 0.6014)
                # if user_name == 'samxu11': # or user_name == 'niuzige1':
                #     page.mouse.click(W * 0.4539, H * 0.4361)
                # else:
                #     page.mouse.click(W * 0.4062, H * 0.6014)
                time.sleep(3)
                print(f'{user_name} 正在去打boss路上 {k}')
            # 关地图
            page.keyboard.press("Escape")

            if user_name == 'samxu11':
                # 向上走
                for d in range(30):
                    page.keyboard.down("w")
                    page.wait_for_timeout(0.05)
                    page.keyboard.up("w")

            # 打 boss
            for k in range(90):
                print(f'{user_name} 到boss了吗 {k}')
                # 更进一步，检测抢归属，自动复活重新跑
                time.sleep(3)
                taichu_lijiefuhuo(page, user_name)

            # 刷小怪次数
            p_count = 36

            # 3.打完 boss，上午会 回去刺探
            if func.is_now_in_range("11:00", "11:12"):
                print(f'{user_name} 打完 boss，去刺探任务')
                huicheng_ok(page)
                time.sleep(2)
                close_right_dialog(page)
                page.mouse.click(kua_fu_location[0], kua_fu_location[1])
                time.sleep(1.5)
                page.mouse.click(tai_chu_location[0] + 4, tai_chu_location[1] + 3)
                time.sleep(1.15)
                page.mouse.click(W * 0.491, H * 0.5639)
                time.sleep(1.8)
                # 检查地图
                clip = {"x": W * 0.8, "y": 0, "width": W, "height": H * 0.25}
                location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                              "./img/ditu_taijizhanchang.png", clip['x'], clip['y'],
                                                              0.9, False)
                if location is None:
                    return False
                # 刺探任务
                taichu_citanrenwu(page, user_name)
                # p_count = p_count - 12

            # 4.打小怪
            for p in range(p_count):
                print(f'{user_name} 在太初打小怪 {p}')
                # 随机一次，刷点小怪
                page.keyboard.press("8")
                time.sleep(5)
            if func.is_now_in_range("21:00", "21:15"):
                # ----------- begin ------ 已经进入活动，领取跨服活跃
                lingqu_kuafu_huoyue(page, user_name)
                # ----------- end ------ 已经进入活动，领取跨服活跃
            return True

        wait_time = 84
        if func.is_now_in_range("10:57", "11:03") and user_name != 'samxu11' and user_name != 'niuzige1':
            # 是上午第一次进入太初，进行刺探任务
            for _ in range(120):
                if func.is_now_in_range("11:00", "11:03"):
                    time.sleep(1)
                    break
                time.sleep(2)
            if func.is_now_in_range("11:00", "11:03"):
                # 在11点，进行情报刺探
                if taichu_citanrenwu(page, user_name):
                    wait_time = wait_time - 60

        # 已经进入地图，在太初待 ? 分钟
        for i in range(wait_time):
            print('在太初待机')
            time.sleep(5)
            # 随机一次，刷点小怪
            page.keyboard.press("8")

        if func.is_now_in_range("21:00", "21:15"):
            # ----------- begin ------ 已经进入活动，领取跨服活跃
            lingqu_kuafu_huoyue(page, user_name)
            # ----------- end ------ 已经进入活动，领取跨服活跃
        return True

    return False


# 太初的任务刺探
def taichu_citanrenwu(page, user_name):
    if user_name != 'niuzige1' and user_name != '13831268047' and user_name != 'samxu11':
        print(f'{user_name} 不支持自动任务刺探')
        return False
    print(f'{user_name} 刺探任务')

    time.sleep(3)

    close_xianwang(page)

    # 超级屏蔽
    chaoji_pingbi(page)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 先向下走一点
    time.sleep(1)
    close_xiang_mo_dialog(page)
    page.mouse.click(W * 0.5, H * 0.71)
    time.sleep(2)
    # for i in range(10):
    #     page.keyboard.down("s")
    #     page.wait_for_timeout(0.01)
    #     page.keyboard.up("s")

    # 找刺探任务
    for i in range(36):
        close_xiang_mo_dialog(page)
        clip = {"x": W * 0.35, "y": H * 0.3, "width": W * 0.8, "height": H * 0.9}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/taichu_citanrenwu.png", clip['x'], clip['y'], 0.93, False)
        if location is None:
            time.sleep(1)
            if i < 3:
                page.keyboard.down("s")
                page.wait_for_timeout(0.01)
                page.keyboard.up("s")
            time.sleep(0.85)
            say_ben_di(page, '我找不到刺探任务了，请不要遮挡刺探任务。', user_name)
            time.sleep(0.5)
            continue
        page.mouse.click(location[0] + 18, location[1] + 40)
        time.sleep(5.9)
        break

    # 是否有次数
    clip = {"x": W * 0.54, "y": H * 0.72, "width": W * 0.78, "height": H * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/taichu_cishu_0.png", clip['x'], clip['y'], 0.98, False)
    if location is not None:
        print(f'{user_name} 刺探任务没有次数了')
        return False

    for i in range(3):
        # 找领取任务
        is_ok = False
        for j in range(20):
            close_xiang_mo_dialog(page)
            clip = {"x": W * 0.35, "y": H * 0.65, "width": W * 0.8, "height": H * 0.88}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/taichu_lingqurenwu.png", clip['x'], clip['y'], 0.95, False)
            if location is not None:
                page.mouse.click(location[0], location[1])
                time.sleep(2)
            # 找刷新任务
            clip = {"x": W * 0.25, "y": H * 0.7, "width": W * 0.5, "height": H * 0.881}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/taichu_shuaxinrenwu.png", clip['x'], clip['y'],0.95, False)
            if location is None:
                # 没找到刷新情报，可能是弹窗误点
                time.sleep(1.69)
                continue
            is_ok = True
            break
        if not is_ok:
            return False

        # 一键满级
        is_ok = False
        # if user_name == '13831268047' or user_name == 'samxu11' or user_name == 'niuzige1':
        # if user_name == 'samxu11' or user_name == 'niuzige1':
        if user_name == 'samxu11':
            for j in range(6):
                close_xiang_mo_dialog(page)
                clip = {"x": W * 0.6, "y": H * 0.55, "width": W * 0.8, "height": H * 0.88}
                location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/taichu_yijiandingji.png", clip['x'], clip['y'], 0.95, False)
                if location is not None:
                    page.mouse.click(location[0], location[1])
                    time.sleep(2)
                    is_ok = True
                    break
                time.sleep(2)
        else:
            # 刷新任务 不用一键满级后，改用刷新任务。刷新 ? 次，不管什么等级都去
            for j in range(9):
                clip = {"x": W * 0.25, "y": H * 0.7, "width": W * 0.5, "height": H * 0.88}
                location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/taichu_shuaxinrenwu.png", clip['x'], clip['y'], 0.95, False)
                if location is None:
                    time.sleep(2)
                    continue
                for k in range(10):
                    page.mouse.click(location[0], location[1])
                    time.sleep(1.55)
                is_ok = True
                break
        if not is_ok:
            return False

        # 前往刺探
        is_ok = False
        for j in range(9):
            clip = {"x": W * 0.5, "y": H * 0.68, "width": W * 0.8, "height": H * 0.88}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/taichu_qianwangcitan.png", clip['x'], clip['y'], 0.95, False)
            if location is not None:
                page.mouse.click(location[0], location[1])
                time.sleep(5)
                is_ok = True
                break
            time.sleep(2)
        if not is_ok:
            return False

        # 刺探情报
        for j in range(10):
            time.sleep(1)
            clip = {"x": W * 0.4, "y": H * 0.65, "width": W * 0.65, "height": H * 0.88}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/taichu_citanqingbao.png", clip['x'], clip['y'], 0.95,False)
            if location is None:
                time.sleep(1)
                continue
            page.mouse.click(location[0], location[1])
            time.sleep(5)
            break

        # 前往交付
        for j in range(6):
            time.sleep(1)
            clip = {"x": W * 0.4, "y": H * 0.65, "width": W * 0.65, "height": H * 0.88}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/taichu_jiaofuqingbao.png", clip['x'], clip['y'], 0.95,False)
            if location is None:
                time.sleep(1)
                continue
            page.mouse.click(location[0], location[1])
            time.sleep(5)
            break

        # 交付任务
        for j in range(6):
            time.sleep(1)
            clip = {"x": W * 0.4, "y": H * 0.65, "width": W * 0.65, "height": H * 0.88}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/taichu_jiaofurenwu.png", clip['x'], clip['y'], 0.95,False)
            if location is None:
                time.sleep(1)
                continue
            page.mouse.click(location[0], location[1])
            time.sleep(5)
            page.mouse.click(W*0.5, H*0.6561)
            time.sleep(1)
            break
    return True


def close_ai_guoqi(page, user_name):
    if 'samxu11' != user_name:
        return False
    w = func.get_page_w(page)
    h = func.get_page_h(page)

    # ai 助手过期
    clip = {"x": w * 0.45, "y": h * 0.55, "width": w * 0.6, "height": h * 0.69}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/a_guoqi.png", clip['x'], clip['y'], 0.95, False)
    if location is not None:
        page.mouse.click(w * 0.6398, h * 0.4583)
        time.sleep(0.25)

    # 神龙箱 过期
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/shen_long_xiang_guo_qi.png", clip['x'], clip['y'], 0.95, False)
    if location is not None:
        page.mouse.click(w * 0.632, h * 0.4361)
        time.sleep(0.25)

    return True


# 关闭仙王弹窗
def close_xianwang(page):
    page.keyboard.press("Escape")
    time.sleep(0.115)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    clip = {"x": W * 0.5, "y": H * 0.5, "width": W * 0.75, "height": H * 0.75}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xianwang_qianwangmobai.png", clip['x'], clip['y'], 0.95, False)
    if location is None:
        return False

    close_right_dialog(page)

    # 点击关闭仙王
    page.mouse.click(W * 0.707, H * 0.3903)
    time.sleep(0.25)
    return True


# 关闭boss复活弹窗
def boss_fuhuo_dialog_close(page, screenshot=None, clip=None):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    if screenshot is None:
        clip = {"x": W * 0.69, "y": H * 0.2, "width": W * 0.9, "height": H * 0.5}
        screenshot = page.screenshot(full_page=False, clip=clip)

    location = gamelib.find_pic.find_image_in_img(screenshot,"./img/boss_fuhuo_dialog_close.png", clip['x'], clip['y'], 0.951,False)
    if location is None:
        return False
    page.mouse.click(location[0] + 2, location[1] + 2)
    time.sleep(0.05)
    return True


# 关闭右侧弹窗
def close_right_dialog(page):
    boss_fuhuo_dialog_close(page)
    close_right_top_dialog(page)


# 关闭右侧的强制弹窗
def close_right_top_dialog(page):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    # 右侧弹窗
    clip = {"x": W * 0.71, "y": H * 0.15, "width": W, "height": H * 0.4}
    for i in range(3):
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/close_right_dialog.png", clip['x'], clip['y'], 0.935, False)
        if location is None:
            break
        page.mouse.click(location[0], location[1])
        time.sleep(0.05)
        print('关闭右侧的强制弹窗')


# 关闭右下角弹窗
def close_right_bottom_dialog(page):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    # 右下角弹窗
    clip = {"x": W * 0.78, "y": H * 0.5, "width": W*0.9, "height": H * 0.72}
    for i in range(3):
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/close_bottom.png", clip['x'], clip['y'], 0.935, False)
        if location is None:
            break
        page.mouse.click(location[0]+1, location[1]+1)
        time.sleep(0.1)
        print('关闭右下角的强制弹窗')


# 领取跨服活跃
def lingqu_kuafu_huoyue(page, user_name):
    print(f'{user_name} 领取跨服活跃')
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    close_right_dialog(page)

    # 跨服战场
    clip = {"x": W * 0.81, "y": H * 0.15, "width": W, "height": H * 0.45}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/kuafuzhanchang.png", clip['x'], clip['y'], 0.91, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1.5)

    is_ok = False
    for i in range(1):
        # 关闭右下角弹窗，避免挡住活跃
        close_right_bottom_dialog(page)

        # 活跃
        clip = {"x": W * 0.65, "y": H * 0.5, "width": W * 0.8, "height": H * 0.85}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/kf_huoyue.png", clip['x'], clip['y'], 0.94, False)
        if location is None:
            time.sleep(1)
            continue
        page.mouse.click(location[0], location[1])
        time.sleep(1.5)
        is_ok = True
        break

    if not is_ok:
        return False

    for i in range(2):
        # 如果有确定按钮，就点击了
        clip = {"x": W * 0.4, "y": H * 0.5, "width": W*0.65, "height": H * 0.8}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/xk_lingqu_jiangli.png", clip['x'], clip['y'], 0.95, False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(1)

        # 领取 中间的
        for j in range(5):
            clip = {"x": W * 0.42, "y": H * 0.35, "width": W * 0.6, "height": H * 0.8}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                          "./img/kf_huoyue_lingqu.png", clip['x'], clip['y'], 0.95,
                                                          False)
            if location is None:
                time.sleep(0.5)
                continue
            page.mouse.click(location[0], location[1])
            time.sleep(0.5)

        source = ['30', '60', '90']
        clips = [{"x": W * 0.37, "y": H * 0.25, "width": W * 0.47, "height": H * 0.41},
                 {"x": W * 0.47, "y": H * 0.25, "width": W * 0.62, "height": H * 0.41},
                 {"x": W * 0.62, "y": H * 0.25, "width": W * 0.75, "height": H * 0.41}]
        for inx in range(len(source)):
            sour = source[inx]
            # 领取 90 达标的
            time.sleep(1)
            clip = clips[inx]
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),f"./img/kf_huoyue_{sour}.png", clip['x'], clip['y'], 0.95, False)
            if location is not None:
                page.mouse.click(location[0]+5, location[1] - 30)
                time.sleep(1)

            # 领取
            clip = {"x": W * 0.4, "y": H * 0.5, "width": W * 0.6, "height": H * 0.68}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/kf_huoyue_90_lingqu.png", clip['x'], clip['y'], 0.95, False)
            if location is None:
                time.sleep(1)
                continue
            page.mouse.click(location[0], location[1])
            time.sleep(1)

    page.keyboard.press("Escape")
    time.sleep(1)
    return True


# 虚空活动
def goto_xu_kong(page, user_name=''):
    # 不在时间，直接返回
    if not func.is_now_in_range("19:30", "19:54"):
        return False
    time.sleep(1)

    if func.is_now_in_range("19:29", "19:34"):
        say_ben_di(page, f'虚空时间{func.get_now_hh_mm()}')

    page.keyboard.press("Escape")
    time.sleep(0.13)

    # 回城去，避免掉落物品影响后续识图
    huicheng_ok(page)
    func.delay(page, 1)

    close_xianwang(page)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    close_right_dialog(page)

    for i in range(3):
        # 查找虚空活动 - 点击前往
        clip = {"x": W * 0.65, "y": H * 0.1, "width": W, "height": H * 0.5}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xk_dianjiqianwang.png", clip['x'], clip['y'], 0.9, False)
        if location is None:
            # 查找图标
            close_right_dialog(page)
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                          "./img/xk_jinxingzhong.png", clip['x'], clip['y'], 0.9,
                                                          False)
            if location is None:
                time.sleep(1)
                continue
            page.mouse.click(location[0], location[1])
            time.sleep(1)
        else:
            page.mouse.click(location[0], location[1])
            time.sleep(2)
            break

    # 参与活动
    # for i in range(40):
    #     clip = {"x": W * 0.25, "y": H * 0.4, "width": W*0.75, "height": H * 0.15}
    #     location = gamelib.find_pic.find_images_in_img(page.screenshot(full_page=False, clip=clip),
    #                                                   ["./img/xk_canyu.png", "./img/xk_canyu2.png", "./img/xk_canyu3.png", "./img/xk_canyu4.png"], clip['x'], clip['y'], 0.86,
    #                                                   False)
    #     if location is None:
    #         time.sleep(0.25)
    #         continue
    #     page.mouse.click(location[0], location[1])
    #     time.sleep(2)

    time.sleep(3)
    page.mouse.click(W * 0.4978, H * 0.747)
    time.sleep(3)

    # 查看是否已经进入地图
    if find_ditu(page, "./img/ditu_xukong.png") is None:
        return False

    # ----------- begin ------ 已经进入活动，领取跨服活跃
    time.sleep(1)
    lingqu_kuafu_huoyue(page, '')
    # ----------- end ------ 已经进入活动，领取跨服活跃

    for i in range(150):
        print(f'{user_name} 正在参与虚空活动 {i}')
        time.sleep(10)
        if my_data.is_big_account(user_name):
            if func.is_now_in_range("19:36", "19:37") or func.is_now_in_range("19:46", "19:47"):
                # 退出，去打降魔
                print(f'短暂退出虚空')
                break
        if func.is_now_after(19, 55):
            print('活动已经结束')
            break
        if find_ditu(page, "./img/ditu_xukong.png") is None:
            return False

    # 回城
    page.keyboard.press("7")
    time.sleep(1)

    # 确定
    clip = {"x": W * 0.25, "y": W * 0.25, "width": W*0.85, "height": H * 0.8}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xk_likai_ok.png", clip['x'], clip['y'], 0.9, False)
    if location is not None:
        page.mouse.click(location[0], location[1])
        time.sleep(1)
    time.sleep(0.5)
    return True


# 阵营战
def goto_zheng_ying_zhan(page, user_name=''):
    # 不在时间，直接返回
    if not func.is_now_in_range("19:58", "20:12"):
        return False

    # 周一到周五才是阵营战
    if datetime.datetime.now().weekday() not in (0, 1, 2, 3, 4):
        return False

    say_ben_di(page, f'阵营战时间{func.get_now_hh_mm()}')

    page.keyboard.press("Escape")
    time.sleep(0.1)

    # 回城去，避免掉落物品影响后续识图
    huicheng_ok(page)

    close_xianwang(page)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    is_ok = False
    if func.is_now_in_range("19:58", "20:12"):
        for i in range(180):
            close_right_dialog(page)
            # 查找活动 进行中
            clip = {"x": W * 0.7, "y": H * 0.1, "width": W, "height": H * 0.501}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/zyz_jinxingzhon.png", clip['x'], clip['y'], 0.9,False)
            if location is None:
                time.sleep(1)
                continue
            page.mouse.click(location[0], location[1])
            time.sleep(2)

            # 点击前往
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xk_dianjiqianwang.png", clip['x'], clip['y'], 0.9, False)
            if location is None:
                continue
            page.mouse.click(location[0], location[1])
            time.sleep(2.5)

            # 立即参与
            page.mouse.click(W * 0.4978, H * 0.747)
            time.sleep(2)

            # 查看是否已经进入地图
            for j in range(5):
                if find_ditu(page, "./img/ditu_zhengyingzhan.png") is not None:
                    is_ok = True
                    break
                time.sleep(1)
            if is_ok:
                break
    if not is_ok:
        return False

    for i in range(3600):
        print(f'{user_name} 正在参与阵营战活动 {i}')
        clip = {"x": W * 0.25, "y": H * 0.25, "width": W*0.75, "height": H * 0.75}
        location = gamelib.find_pic.find_images_in_img(page.screenshot(full_page=False, clip=clip),
                                                      ["./img/zyz_lijifuhuo.png", "./img/zyz_lijifuhuo2.png"], clip['x'], clip['y'], 0.9, False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(0.75)
            # page.keyboard.press("z")
        page.keyboard.press("z")

        if i % 100 == 0:
            if find_ditu(page, "./img/ditu_zhengyingzhan.png") is None:
                break

        time.sleep(0.5)
        if func.is_now_after(20, 15):
            print('阵营战 活动已经结束')
            time.sleep(5)
            break

    # 打完之后会有个确定按钮
    func.delay(page, 2)
    huicheng_ok(page)
    func.delay(page, 1)
    clip = {"x": W * 0.3, "y": H * 0.4, "width": W * 0.7, "height": H * 0.9}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/zhen_ying_zhan_finish_ok.png", clip['x'], clip['y'], 0.91, False)
    if location is not None:
        page.mouse.click(location[0], location[1])
    else:
        page.mouse.click(W * 0.4883, H * 0.652)

    time.sleep(1)
    close_xianwang(page)
    time.sleep(1)

    return True


def goto_mo_zu_ru_qin_by_auto_time(page, user_name=''):
    # 不在时间，直接返回
    if not func.is_now_in_range("20:35", "20:41"):
        return False
    return goto_mo_zu_ru_qin(page, user_name)


# 魔族入侵
def goto_mo_zu_ru_qin(page, user_name=''):
    # 不在时间，直接返回
    if not func.is_now_in_range("20:30", "20:41"):
        return False

    say_ben_di(page, f'魔族时间{func.get_now_hh_mm()}')

    page.keyboard.press("Escape")
    time.sleep(0.1)

    # 回城去，避免掉落物品影响后续识图
    huicheng_ok(page)

    close_xianwang(page)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    close_right_dialog(page)

    # 查找活动 - 点击前往
    for i in range(3):
        clip = {"x": W * 0.7, "y": H * 0.1, "width": W, "height": H * 0.502}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xk_dianjiqianwang.png", clip['x'], clip['y'], 0.9, False)
        if location is None:
            # 查找图标
            close_right_dialog(page)
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                          "./img/mz_jinxingzhon.png", clip['x'], clip['y'], 0.9,
                                                          False)
            if location is None:
                time.sleep(1)
                continue
            page.mouse.click(location[0], location[1])
            time.sleep(1)
        else:
            page.mouse.click(location[0], location[1])
            time.sleep(2)
            break

    # 进入
    clip = {"x": W * 0.5, "y": H*0.4, "width": W*0.8, "height": H * 0.9}
    location_jinru = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/mz_jinru.png", clip['x'], clip['y'], 0.9, False)
    if location_jinru is not None:
        page.mouse.click(location_jinru[0], location_jinru[1])
        time.sleep(1)
        # 确定
        clip = {"x": W * 0.4, "y": H * 0.4, "width": W * 0.7, "height": H * 0.8}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/mz_ok.png", clip['x'], clip['y'], 0.9, False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(1)
        # 进入
        page.mouse.click(location_jinru[0], location_jinru[1])
        time.sleep(1)

    # 查看是否已经进入地图
    if find_ditu(page, "./img/ditu_mozuruqin.png") is None:
        return False

    # 向中间走两次
    for i in range(4):
        page.mouse.click(W*0.25, H*0.5)
        time.sleep(2)
    # page.keyboard.press("z")

    for i in range(400):
        print('正在参与魔族入侵活动')
        time.sleep(3)

        # 加一个去安全复活的检测，安全复活后开启自动战斗
        clip = {"x": W * 0.3, "y": H * 0.5, "width": W * 0.5, "height": H * 0.68}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/mozu_anquanfuhuo.png", clip['x'], clip['y'], 0.931, False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(0.75)
            page.keyboard.press("z")

        # 检测是否已经打完
        clip = {"x": W * 0.88, "y": H * 0.51, "width": W, "height": H * 0.555}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/mozu_finish.png", clip['x'], clip['y'], 0.971, False)
        if location is not None:
            print(f'{user_name} 魔族已打完')
            time.sleep(11)
            break

        if func.is_now_after(20, 48):
            print('活动已经结束')
            break
        if find_ditu(page, "./img/ditu_mozuruqin.png") is None:
            return False

    for i in range(10):
        # 回城
        page.keyboard.press("7")
        time.sleep(1)

        # 确定
        clip = {"x": W * 0.25, "y": W * 0.25, "width": W*0.85, "height": H * 0.8}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/mz_ok.png", clip['x'], clip['y'], 0.911, False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(1)
        # 如果没回天启城，就继续回城
        if find_tianqicheng(page) is None:
            time.sleep(6)
            continue
        break

    # 领取每日活跃
    lingqu_meirihuoyue(page, user_name)

    return True


# bengkui_refresh 崩溃刷新
def bengkui_refresh(page, user_name=''):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    clip = {"x": W * 0.25, "y": H * 0.2, "width": W * 0.8, "height": H * 0.8}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/bengkuile.png",
                                                  clip['x'], clip['y'],
                                                  0.9, False)
    if location is None:
        return False

    gamelib.log3.logger.info(f'页面崩溃')
    page.evaluate("window.location.href = window.location.href")
    time.sleep(5)
    for i in range(40):
        if find_huicheng(page) is None:
            time.sleep(1)
            continue
        page.keyboard.press("z")
        time.sleep(0.75)

        close_ai_guoqi(page, user_name)
        # 关闭仙王窗口
        close_xianwang(page)
        break
    time.sleep(0.2)
    return True


# 获取刷图必要坐标
def get_shuatu_init_position(page):
    return find_tiao_zhan_boss_position(page), find_suiji(page)


tiao_zhan_boss_position = None


def find_tiao_zhan_boss_position(page):
    w = func.get_page_w(page)
    h = func.get_page_h(page)

    global tiao_zhan_boss_position
    # 寻找 调整boss坐标
    if tiao_zhan_boss_position is None:
        for i in range(30):
            clip = {"x": w*0.7, "y": 0, "width": w, "height": h*0.25}
            tiao_zhan_boss_position = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/tiaozhanboss.png", clip['x'], clip['y'],
                                                          0.9, False)
            if tiao_zhan_boss_position is not None:
                break
            time.sleep(0.5)
            bengkui_refresh(page)
    return tiao_zhan_boss_position


def find_suiji(page):
    w = func.get_page_w(page)
    h = func.get_page_h(page)
    # 寻找随机的坐标
    suiji_posotion = None
    for i in range(10):
        clip = {"x": w//2, "y": h*0.75, "width": w*0.9, "height": h}
        suiji_posotion = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/suiji.png", clip['x'], clip['y'], 0.9, False)
        if suiji_posotion is not None:
            break
        time.sleep(0.15)
        bengkui_refresh(page)
    return suiji_posotion


# 领取每日活跃
def lingqu_meirihuoyue(page, user_name):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    time.sleep(0.5)

    # 每日活跃
    clip = {"x": W * 0.55, "y": 0, "width": W*0.71, "height": H * 0.31}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/mrhy.png", clip['x'], clip['y'],0.93, False)
    if location is None:
        return False
    page.mouse.click(location[0]+3, location[1])
    time.sleep(1.5)

    # 领取活跃度
    clip = {"x": W * 0.25, "y": H * 0.2, "width": W*0.75, "height": H * 0.8}
    for i in range(15):
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/mrhy_lingqu.png", clip['x'], clip['y'], 0.925, False)
        if location is None:
            break
        page.mouse.click(location[0], location[1])
        time.sleep(1)

    # 领取奖励
    clip = {"x": W * 0.25, "y": H * 0.2, "width": W*0.73, "height": H * 0.41}
    arr = ['10', '30', '60', '100', '150', '200', '250']
    for i in range(len(arr)):
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), f"./img/mrhy_{arr[i]}.png", clip['x'], clip['y'], 0.925, False)
        if location is None:
            continue
        page.mouse.click(location[0], location[1])
        time.sleep(0.5)

    page.keyboard.press("Escape")
    time.sleep(0.1)
    return True


# global_new_day_lingqu = {}
# lock_global_new_day_lingqu = threading.Lock()
#
#
# def add_global_new_day_lingqu(user_name, val):
#     with lock_global_new_day_lingqu:                 # 所有写操作都必须放在锁里
#         global_new_day_lingqu[user_name] = val
#
#
# def get_global_new_day_lingqu(user_name):
#     with lock_global_new_day_lingqu:                 # 若需要一致性也可加读锁
#         return global_new_day_lingqu.get(user_name, 0)


store_new_day_lingqu = ExpireDict(ttl_seconds=9000)


# 新一天要领取的东西
def new_day_lingqu(page, user_name):
    if not func.is_now_in_range("00:00", "01:00"):
        return False
    if 1 == store_new_day_lingqu.get(user_name):
        return False
    store_new_day_lingqu.set(user_name, 1)

    page.keyboard.press("Escape")
    time.sleep(0.2)
    huicheng_ok(page)
    time.sleep(0.1)

    # 领取七天登录福利
    qi_tian_ling_qu(page, user_name)
    print(f'{user_name} 完成新一天的领取')

    # 领取帮会宝箱
    banghui_fuli_baoxiang(page, user_name)

    # 扫荡修罗
    sao_dang_xiu_luo(page, user_name)

    # 如果是周一，就去打组队副本

    return True


# 扫荡修罗
def sao_dang_xiu_luo(page, user_name):
    print(f'{user_name} 扫荡修罗')
    # 寻找 调整boss坐标
    close_right_dialog(page)
    clip = {"x": func.get_page_w(page)*0.7, "y": 0, "width": func.get_page_w(page), "height": func.get_page_h(page)*0.25}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/tiaozhanboss.png", clip['x'], clip['y'],0.9, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1.25)

    # 修罗
    close_right_dialog(page)
    clip = func.get_clip(page, 0.67, 0.25, 0.8, 0.6)
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xiuluo.png", clip['x'], clip['y'],0.9, False)
    if location is None:
        return False
    page.mouse.click(location[0]+1, location[1])
    time.sleep(1)

    # 扫荡
    clip = func.get_clip(page, 0.58, 0.68, 0.8, 0.83)
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xiuluo_saodang.png", clip['x'], clip['y'],0.9, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(0.75)

    # 点中间
    page.mouse.click(func.get_page_w(page)*0.5, func.get_page_h(page)*0.5)
    time.sleep(0.1)

    page.keyboard.press("Escape")
    time.sleep(0.15)
    return True


# 回城坐标
hui_cheng_location = None


def huicheng_ok(page):
    global hui_cheng_location
    if hui_cheng_location is None:
        hui_cheng_location = find_huicheng(page)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    if hui_cheng_location is not None:
        page.mouse.click(hui_cheng_location[0]+1, hui_cheng_location[1]+1)
    else:
        page.keyboard.press("7")
    time.sleep(0.75)

    for k in range(2):
        clip = {"x": W * 0.38, "y": H * 0.4, "width": W * 0.64, "height": H * 0.72}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/xianqi_ok.png",
                                                      clip['x'], clip['y'], 0.94, False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(1)
            break
        else:
            time.sleep(0.2)
    return True


store_3v3 = ExpireDict(ttl_seconds=1200)


# 打3次单人匹配3v3
def goto_3v3(page, user_name):
    if user_name != 'niuzige1' and user_name != 'samxu11' and user_name != '13831268047':
        print(f'{user_name} 不支持自动 3v3')
        return False

    if 1 == store_3v3.get(user_name):
        print(f'{user_name} 3v3没次数了')
        return False

    # 芍药单打独斗
    if user_name == 'niuzige1' or user_name == '13831268047':
        if not func.is_now_in_range("12:12", "12:29") and not func.is_now_in_range("19:12", "19:25"):
            return False
        return to_3v3_single(page, user_name)

    # 回收站和小海
    # if user_name == 'niuzige1' or user_name == 'samxu11':
    if user_name == 'samxu11':
        # 只在 每天中午十二点 和 周日晚上19点 打
        if not func.is_now_in_range("11:58", "12:25") and not func.is_now_in_range("18:59", "19:20"):
            return False
        if func.is_now_in_range("18:59", "19:20"):
            # 只有周日才打晚上时段
            if datetime.datetime.now().weekday() != 6:
                print(f'{user_name} 当前周{datetime.datetime.now().weekday()+1} {func.get_now_hh_mm()} 不在组队 3v3 时间')
                return False
        # 可以打，组队三对三
        return to_3v3_group(page, user_name)
    return False


# 组队 三对三
def to_3v3_group(page, user_name):
    w = func.get_page_w(page)
    h = func.get_page_h(page)

    page.keyboard.press("Escape")
    time.sleep(0.11)

    # 回城
    huicheng_ok(page)
    close_xianwang(page)
    time.sleep(1)

    # 买卷
    if func.is_now_in_range("11:58", "12:15"):
        if buy_3v3_juan(page, user_name):
            say_ben_di(page, f'买卷成功,十五秒后组队')
        else:
            say_ben_di(page, f'买卷失败,十五秒后组队')

    time.sleep(1.5)
    # 解散队伍 找 3v3
    clip = {"x": w * 0.651, "y": h * 0.149, "width": w * 0.95, "height": h * 0.35}
    for k in range(9):
        location = gamelib.find_pic.find_images_in_img(page.screenshot(full_page=False, clip=clip),["./img/3v3_jinxingzhong.png", './img/3v3.png'], clip['x'], clip['y'], 0.911, False)
        if location is None:
            time.sleep(1.25)
            continue
        # 打开 3v3
        page.mouse.click(location[0], location[1])
        time.sleep(1)
        # 找解散队伍，如果存在就解散
        clip = {"x": w * 0.44, "y": h * 0.65, "width": w * 0.62, "height": h * 0.85}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/3v3_jiesanduiwu.png", clip['x'], clip['y'], 0.935, False)
        if location is not None:
            print(f'{user_name} 解散 3v3 队伍')
            page.mouse.click(location[0], location[1])
            time.sleep(1)
        break

    time.sleep(7)
    say_ben_di(page, f'三对三时间{func.get_now_hh_mm()} 等待组队')

    # 900 * 2 = 半小时
    is_use_juan_count = 0 # 吃卷次数
    for i in range(900):
        if not func.is_now_in_range("11:58", "12:28") and not func.is_now_in_range("18:58", "19:29"):
            print(f'{user_name} 过了3对3时间')
            break
        time.sleep(2)
        print(f'{user_name} 正在组队 3v3 ...{i}')
        # 找组队邀请 提示
        clip = {"x": w * 0.39, "y": h * 0.32, "width": w * 0.6133, "height": h * 0.46}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/3v3_zudui_tishi.png", clip['x'], clip['y'], 0.92, False)
        if location is not None:
            # 组队邀请确定
            clip = {"x": w * 0.39, "y": h * 0.51, "width": w * 0.6133, "height": h * 0.68}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/3v3_zudui_queding.png", clip['x'], clip['y'], 0.92,False)
            if location is not None:
                page.mouse.click(location[0], location[1])
                time.sleep(0.5)
                say_ben_di(page, f'我加入队伍了')

        # 组队3v3，由队长发起匹配

        # 检测奖励领取 弹窗
        clip = {"x": w * 0.3, "y": h * 0.35, "width": w * 0.65, "height": h * 0.81}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/3v3_guanbitangchuang.png", clip['x'], clip['y'], 0.94,False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(3)

            # 检测次数，如果是 0 次就去吃卷，如果卷也没了，就
            page.keyboard.press("Escape")
            time.sleep(0.25)
            close_right_dialog(page)

            is_fin = False
            for fin in range(3):
                # 3v3 进行中
                clip = {"x": w * 0.65, "y": h * 0.149, "width": w * 0.95, "height": h * 0.35}
                location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/3v3.png", clip['x'], clip['y'], 0.925, False)
                if location is None:
                    time.sleep(1)
                    continue
                page.mouse.click(location[0], location[1])
                time.sleep(1)
                is_fin = True
                break
            if not is_fin:
                continue

            # 还有次数吗
            clip = {"x": w * 0.245, "y": h * 0.7, "width": w * 0.43, "height": h * 0.84}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                          "./img/3v3_cishu0.png", clip['x'], clip['y'], 0.989, False)
            if location is None:
                say_ben_di(page, f'我还有次数')
                continue
            if 0 == is_use_juan_count:
                say_ben_di(page, f'等等我吃卷')
                if use_3v3_juan(page, user_name):
                    say_ben_di(page, f'吃卷成功')
                    is_use_juan_count += 1
                    continue
                say_ben_di(page, f'没找到卷')
                store_3v3.set(user_name, 1)
                break
            say_ben_di(page, f'没次数也没卷了')
            store_3v3.set(user_name, 1)
            break

    print(f'{user_name} 组队3对3完成')
    return True


# 买3v3卷
def buy_3v3_juan(page, user_name):
    page.keyboard.press("Escape")
    time.sleep(0.11)

    w = func.get_page_w(page)
    h = func.get_page_h(page)

    # 打开商城
    clip = {"x": w * 0.64, "y": 0, "width": w, "height": h * 0.32}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                  "./img/shangcheng.png", clip['x'], clip['y'], 0.935, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(2.5)

    clip = {"x": w * 0.381, "y": h * 0.51, "width": w * 0.52, "height": h * 0.68}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                  "./img/3v3_zudui_cancel.png", clip['x'], clip['y'], 0.921, False)
    if location is not None:
        page.mouse.click(location[0], location[1])
        time.sleep(0.25)

    # 3v3 卷
    clip = {"x": w * 0.6, "y": h*0.55, "width": w*0.76, "height": h * 0.77}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                  "./img/shangcheng_3v3.png", clip['x'], clip['y'], 0.935, False)
    if location is None:
        return False
    # 购买
    for k in range(10):
        clip = {"x": w * 0.38, "y": h * 0.51, "width": w * 0.52, "height": h * 0.68}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/3v3_zudui_cancel.png", clip['x'], clip['y'], 0.92, False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(0.25)
        page.mouse.click(w*0.69, h*0.6875)
        time.sleep(0.51)
    page.keyboard.press("Escape")
    time.sleep(0.125)
    return True


# 吃卷 3v3
def use_3v3_juan(page, user_name):
    page.keyboard.press("Escape")
    time.sleep(0.1)

    w = func.get_page_w(page)
    h = func.get_page_h(page)
    # 吃卷：打开背包，可使用，3v3卷，批量使用，确定使用
    page.keyboard.press("b")
    time.sleep(2.5)

    # 可使用
    clip = {"x": w * 0.21, "y": h * 0.35, "width": w * 0.36, "height": h * 0.52}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                  "./img/beibao_keshiyong.png", clip['x'], clip['y'], 0.935, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    # 3v3 卷
    close_right_dialog(page)
    clip = {"x": w * 0.33, "y": h * 0.21, "width": w * 0.72, "height": h * 0.64}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                  "./img/beibao_3v3_juan.png", clip['x'], clip['y'], 0.935, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    # 批量使用
    clip = {"x": w * 0.33, "y": h * 0.21, "width": w * 0.55, "height": h * 0.63}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                  "./img/beibao_piliangshiyong.png", clip['x'], clip['y'], 0.935, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    # 确定
    clip = {"x": w * 0.38, "y": h * 0.3, "width": w * 0.65, "height": h * 0.71}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/beibao_piliangshiyong_ok.png", clip['x'], clip['y'], 0.935, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(0.5)
    return True


# 单人 三对三
def to_3v3_single(page, user_name):
    say_ben_di(page, f'三对三时间{func.get_now_hh_mm()}')

    page.keyboard.press("Escape")
    time.sleep(0.1)

    # 回城
    huicheng_ok(page)

    close_xianwang(page)
    time.sleep(1)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 打 3 次
    for i in range(10):
        page.keyboard.press("Escape")
        time.sleep(0.2)

        # 过时判断
        if func.is_now_in_range("12:10", "12:33"):
            if func.is_now_after(12, 30):
                break
        if func.is_now_in_range("19:10", "19:33"):
            if func.is_now_after(19, 28):
                break

        close_right_dialog(page)

        # 3v3 进行中
        clip = {"x": W * 0.65, "y": H * 0.15, "width": W * 0.9, "height": H * 0.35}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/3v3.png", clip['x'], clip['y'], 0.915, False)
        if location is None:
            return False
        page.mouse.click(location[0] + 5, location[1] + 3)
        time.sleep(2.1)

        # 还有次数吗
        clip = {"x": W * 0.25, "y": H * 0.7, "width": W * 0.43, "height": H * 0.84}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/3v3_cishu0.png", clip['x'], clip['y'], 0.989, False)
        if location is not None:
            print(f'{user_name} 3v3 没次数了')
            store_3v3.set(user_name, 1)
            return False

        # 单人匹配
        clip = {"x": W * 0.6, "y": H * 0.69, "width": W * 0.76, "height": H * 0.85}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/3v3_danrenpipei.png", clip['x'], clip['y'], 0.95, False)
        if location is None:
            return False
        page.mouse.click(location[0]+1, location[1]+1)
        time.sleep(0.2)

        # 不断检测当前地图
        p = 0
        for i in range(40):
            print(f'{user_name} 3v3...')
            time.sleep(6)

            if find_ditu(page, "./img/ditu_3v3.png") is not None:
                print(f'{user_name} 正在3v3 赛场中')
                continue

            # 找取消匹配，找到表示已经在匹配
            quxiao_location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                          "./img/3v3_quxiaopipei.png", clip['x'], clip['y'], 0.95,
                                                          False)
            if quxiao_location is not None:
                continue
            print(f'{user_name} 3v3 不在匹配 也不在赛场中 重新比赛')

            time.sleep(3)
            # 领取奖励 弹窗
            clip = {"x": W * 0.3, "y": H * 0.35, "width": W * 0.65, "height": H * 0.82}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/3v3_guanbitangchuang.png", clip['x'], clip['y'], 0.946,False)
            if location is not None:
                page.mouse.click(location[0], location[1])
                time.sleep(3)
                break

            # p 不为 1 时才会打断
            p += 1
            if 1 != p:
                break
            else:
                time.sleep(1)
        time.sleep(2)

    print(f'3v3 完成')
    return True


# 仙殿
def goto_xian_dian(page, user_name):
    # 周六仙殿
    if datetime.datetime.now().weekday() != 5:
        return False

    # 不在时间，直接返回
    if not func.is_now_in_range("20:00", "20:30"):
        return False

    say_ben_di(page, f'仙殿时间{func.get_now_hh_mm()}')

    page.keyboard.press("Escape")
    time.sleep(0.11)

    # 回城去，避免掉落物品影响后续识图
    page.keyboard.press("7")
    time.sleep(2)

    close_xianwang(page)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    run_count = 0
    while True:
        if func.is_now_after(20, 31):
            print('仙殿 活动已经结束')
            break
        close_right_dialog(page)

        # 查找活动 - 点击前往
        jinxingzhong_location = None
        for i in range(3):
            clip = {"x": W * 0.65, "y": H * 0.05, "width": W*0.95, "height": H * 0.5}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xk_dianjiqianwang.png", clip['x'], clip['y'], 0.9, False)
            if location is None:
                if jinxingzhong_location is None:
                    close_right_dialog(page)
                    # 查找进行中 图标
                    jinxingzhong_location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                                  "./img/xd_jinxingzhong.png", clip['x'], clip['y'], 0.91,
                                                                  False)
                    if jinxingzhong_location is None:
                        time.sleep(0.5)
                        continue
                page.mouse.click(jinxingzhong_location[0], jinxingzhong_location[1])
                time.sleep(0.5)
            else:
                page.mouse.click(location[0], location[1])
                time.sleep(1)
                break

        # 立即参与
        # time.sleep(1.5)
        # page.mouse.click(W * 0.4978, H * 0.747)
        time.sleep(2)

        # 查看是否已经进入地图
        if find_ditu(page, "./img/di_xd_waidian.png") is None:
            continue

        run_count += 1

        is_to_neidian = False
        for i in range(2000):
            print(f'{user_name} 正在参与 仙殿 活动')
            # 前往内殿，不断点击前往内殿
            wd_location = find_ditu(page, "./img/di_xd_waidian.png")
            if wd_location is not None:
                # 有前往内殿按钮，不断点击前往
                page.mouse.click(W*0.93, H*0.5178)
                is_to_neidian = True
                time.sleep(0.5)

            # 复活检测 ，复活需要前往内殿
            clip = {"x": W * 0.25, "y": H * 0.25, "width": W*0.75, "height": H * 0.75}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),  "./img/xd_anquanfuhuo.png", clip['x'], clip['y'], 0.91, False)
            if location is not None:
                time.sleep(1)
                continue

            # 血量检测，血量低于 15% 就回城，回城需要 重新跑，打断回到外层循环
            # clip = {"x": W * 0.28, "y": H * 0.9, "width": W*0.36, "height": H}
            # location = gamelib.find_pic.find_images_in_img(page.screenshot(full_page=False, clip=clip),  ["./img/canxue.png", "./img/canxue1.png", "./img/canxue2.png"], clip['x'], clip['y'], 0.97, False)
            # if location is not None:
            #     page.keyboard.press("7")
            #     break

            # 在内殿开启自动战斗
            if find_ditu(page, "./img/ditu_xd_neidian.png") is not None:
                if is_to_neidian:
                    # page.keyboard.press("z")
                    is_to_neidian = False

            if func.is_now_after(20, 30):
                print('仙殿 活动已经结束')
                time.sleep(5)
                break
            time.sleep(0.5)

        if func.is_now_after(20, 30):
            print('仙殿 活动已经结束')
            time.sleep(5)
            break

    # 有个确定按钮，没素材，直接重新加载
    page.evaluate("window.location.href = window.location.href")
    time.sleep(5)
    for i in range(21):
        if find_huicheng(page) is not None:
            break
        time.sleep(1)
    time.sleep(1)
    close_xianwang(page)
    time.sleep(1)

    # ----------- begin ------ 已经进入活动，领取跨服活跃
    lingqu_kuafu_huoyue(page, '')
    # ----------- end ------ 已经进入活动，领取跨服活跃
    return True


# 周日仙王
def goto_xian_wang(page, user_name):
    # 周日仙王
    if datetime.datetime.now().weekday() != 6:
        return False

    # 不在时间，直接返回
    if not func.is_now_in_range("19:59", "20:19"):
        return False

    say_ben_di(page, f'仙王时间{func.get_now_hh_mm()}')

    page.keyboard.press("Escape")
    time.sleep(1.115)

    close_xianwang(page)

    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 进行中
    close_right_dialog(page)
    clip = {"x": W * 0.65, "y": H * 0.1, "width": W, "height": H * 0.5}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/xw_jinxingzhong.png", clip['x'], clip['y'], 0.94,False)
    if location is not None:
        page.mouse.click(location[0], location[1])
        time.sleep(1.6)
        clip = {"x": W * 0.44, "y": H * 0.5, "width": W*0.68, "height": H * 0.75}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/xs_jinrudating_zj.png", clip['x'], clip['y'], 0.94, False)
        if location is None:
            return False
        page.mouse.click(location[0], location[1])
        time.sleep(1.5)

    for i in range(300):
        print(f'{user_name} 正在仙王活动')
        # 进入大厅
        clip = {"x": W * 0.72, "y": H * 0.5, "width": W * 0.9, "height": H * 0.9}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/xw_jinrudating.png", clip['x'], clip['y'], 0.95, False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(5)
            continue

        # 进入战场
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/xw_jinruzhanchang.png", clip['x'], clip['y'], 0.95, False)
        if location is not None:
            page.mouse.click(location[0], location[1])
            time.sleep(5)
            continue

        if func.is_now_after(20, 20):
            print('仙王 活动已经结束')
            break
        time.sleep(5)

    # 关闭仙王窗口
    clip = {"x": W * 0.72, "y": H * 0.15, "width": W * 0.85, "height": H * 0.33}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/close_xianwang_hd.png", clip['x'], clip['y'], 0.93, False)
    if location is not None:
        page.mouse.click(location[0], location[1])
        time.sleep(0.5)
    return True


# 附近发言
def say_fu_jin(page, text='', user_name=''):
    w = func.get_page_w(page)
    h = func.get_page_h(page)

    # 附近
    page.mouse.move(w*0.051, h*0.99)
    time.sleep(0.09)
    page.mouse.click(147, 694)
    time.sleep(0.11)

    # 输入框
    page.mouse.click(64, 704)
    time.sleep(0.095)
    page.keyboard.insert_text(text)
    time.sleep(0.1)
    page.keyboard.press("Enter")
    time.sleep(0.1)
    # 点击右上角地图，失去输入框焦点
    page.mouse.click(1206, 38)
    time.sleep(0.1)
    return True


# 本地发言
def say_ben_di(page, text='', user_name=''):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    page.mouse.move(W*0.05, H*0.99)
    time.sleep(0.1)
    page.mouse.click(93, 695)  # 本地发言
    # page.mouse.click(64, 695)  # 跨服发言
    time.sleep(0.1)
    page.mouse.click(64, 704)
    time.sleep(0.1)
    page.keyboard.insert_text(text)
    time.sleep(0.1)
    page.keyboard.press("Enter")
    time.sleep(0.1)
    # 点击右上角地图，失去输入框焦点
    page.mouse.click(1206, 38)
    time.sleep(0.1)
    return True


# 跨服发言
def say_kua_fu(page, text='', user_name=''):
    print(f'{user_name} 跨发说： {text}')
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    page.mouse.move(W*0.05, H*0.99)
    time.sleep(0.1)
    page.mouse.click(64, 695)  # 跨服发言
    time.sleep(0.1)
    page.mouse.click(64, 704)
    time.sleep(0.1)
    page.keyboard.insert_text(text)
    time.sleep(0.1)
    page.keyboard.press("Enter")
    time.sleep(0.1)
    # 点击右上角地图，失去输入框焦点
    page.mouse.click(1206, 38)
    time.sleep(0.1)
    return True


def is_offline(page, user_name=''):
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]
    clip = {"x": W * 0.2, "y": H * 0.2, "width": W * 0.7, "height": H * 0.7}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/zhanghao_offline.png", clip['x'], clip['y'], 0.91, False)
    if location is None:
        return False
    gamelib.log3.logger.info(f'{user_name} 被踢下线了 {func.get_now_hh_mm()}')
    return True


# 抢冠名红包
def hd_guangming_hongbao(page, user_name):
    print(f'{user_name} 抢冠名红包')
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    page.keyboard.press("Escape")
    time.sleep(0.1)
    close_right_dialog(page)

    # 活动
    clip = {"x": W * 0.73, "y": 0, "width": W, "height": H * 0.33}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/hd_home.png", clip['x'], clip['y'], 0.93, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    # 冠名
    clip = {"x": W * 0.7, "y": H*0.2, "width": W*0.8, "height": H * 0.55}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/hd_guanming.png", clip['x'], clip['y'], 0.93, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    # 抢
    clip = {"x": W * 0.5, "y": H*0.45, "width": W*0.68, "height": H * 0.78}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/hd_guanming_qiang.png", clip['x'], clip['y'], 0.93, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    # 再次点击
    page.mouse.click(location[0], location[1])
    time.sleep(0.25)
    return True


# 前往激活图鉴
def tujian_qianwangjihuo(page, user_name):
    print(f'{user_name} 前往激活图鉴')
    viewport = page.viewport_size
    W = viewport["width"]
    H = viewport["height"]

    # 前往激活
    clip = {"x": W * 0.71, "y": H*0.48, "width": W*0.9, "height": H * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/tujian_qwjh.png", clip['x'], clip['y'], 0.935, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1.5)

    # 激活
    clip = {"x": W * 0.58, "y": H*0.64, "width": W*0.76, "height": H * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/tujian_jh.png", clip['x'], clip['y'], 0.935, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(0.25)
    page.mouse.click(location[0], location[1])
    time.sleep(0.25)

    page.keyboard.press("Escape")
    time.sleep(0.25)
    return True


# 切换和平模式
def pk_moshi_he_ping(page, user_name):
    print(f'{user_name} 和平模式')
    w = func.get_page_w(page)
    h = func.get_page_h(page)

    # 和平模式
    clip = {"x": 0, "y": h*0.05, "width": w*0.1, "height": h * 0.18}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/moshi_heping.png", clip['x'], clip['y'], 0.93, False)
    if location is not None:
        print(f'{user_name} 本身就是和平模式')
        return True

    # 点击切换模式
    page.mouse.click(w*0.025, h*0.1389)
    time.sleep(0.5)

    # 切换为和平模式
    page.mouse.click(w*0.082, h*0.1736)
    time.sleep(0.5)
    return True


# 切换帮会模式
def pk_moshi_bang_hui(page, user_name):
    print(f'{user_name} 帮会模式')
    w = func.get_page_w(page)
    h = func.get_page_h(page)

    # 和平模式
    clip = {"x": 0, "y": h*0.05, "width": w*0.1, "height": h * 0.18}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/moshi_banghui.png", clip['x'], clip['y'], 0.93, False)
    if location is not None:
        print(f'{user_name} 本身就是帮会模式')
        return True

    # 点击切换模式
    page.mouse.click(w*0.025, h*0.1389)
    time.sleep(0.5)

    # 切换为帮会模式
    page.mouse.click(w*0.082, h*0.2653)
    time.sleep(0.5)
    return True


# 降魔协助弹窗 关闭
def close_xiang_mo_dialog(page):
    w = func.get_page_w(page)
    h = func.get_page_h(page)
    clip = {"x": w * 0.34, "y": h * 0.61, "width": w * 0.51, "height": h * 0.76}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/xiangmo_xiezhu_gw.png", clip['x'], clip['y'], 0.945, False)
    if location is not None:
        page.mouse.click(location[0], location[1])
        time.sleep(0.2)


# 买每日礼包
def buy_every_day_li_bao(page, user_name):
    w = func.get_page_w(page)
    h = func.get_page_h(page)

    # 开服狂欢
    clip = {"x": w * 0.5, "y": h * 0.05, "width": w * 0.9, "height": h * 0.41}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/kaifukuanghuan.png", clip['x'], clip['y'], 0.925, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1.5)

    # 每日礼包
    clip = {"x": w * 0.22, "y": h * 0.25, "width": w * 0.4, "height": h * 0.6}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),"./img/mei_ri_li_bao.png", clip['x'], clip['y'], 0.93, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1)

    # 购买
    for b in range(9):
        if b == 6:
            for k in range(10):
                page.mouse.move(w * 0.42, h * 0.67)
                time.sleep(0.01)
                page.mouse.wheel(0, 1)
                time.sleep(0.01)

        clip = {"x": w * 0.33, "y": h * 0.56, "width": w * 0.78, "height": h * 0.84}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/mei_ri_li_bao_buy.png", clip['x'], clip['y'], 0.93, False)
        if location is None:
            time.sleep(0.2)
            continue
        for c in range(3):
            page.mouse.click(location[0], location[1])
            time.sleep(0.5)

    print(f'{user_name} 购买每日礼包')
    page.keyboard.press("Escape")

    # 升级古宝
    page.mouse.click(w * 0.5, h * 0.5)
    time.sleep(0.3)

    # 打开古宝
    page.mouse.click(w * 0.4977, h * 0.9069)
    time.sleep(1.5)

    gu_bao_arr = [[0.7289, 0.4069], [0.7328, 0.4861], [0.7344, 0.5625]]
    # 切换各个古宝
    for i in range(len(gu_bao_arr)):
        gu = gu_bao_arr[i]

        close_right_dialog(page)

        page.mouse.click(w * gu[0], h * gu[1])
        time.sleep(1.5)

        # 找 升星
        clip = {"x": w * 0.32, "y": h * 0.4, "width": w * 0.7, "height": h * 0.84}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/gu_bao_sheng_xing.png", clip['x'], clip['y'], 0.93, False)
        if location is None:
            # 升阶
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                          "./img/gu_bao_sheng_jie.png", clip['x'], clip['y'], 0.93,False)
            if location is not None:
                page.mouse.click(location[0], location[1])
                time.sleep(1)
            else:
                continue
        for k in range(10):
            page.mouse.click(location[0], location[1])
            time.sleep(0.25)
    print(f'{user_name} 古宝 ok')
    page.keyboard.press("Escape")
    time.sleep(0.2)
    return True


# 组队副本
def go_to_zu_dui_fu_ben(page, user_name):
    print(f'{user_name} 组队副本')

    page.keyboard.press("Escape")
    time.sleep(0.2)

    w = func.get_page_w(page)
    h = func.get_page_h(page)

    # 跨服战场
    close_right_dialog(page)
    clip = {"x": w * 0.801, "y": h * 0.15, "width": w, "height": h * 0.5}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                         "./img/kuafuzhanchang.png", clip['x'], clip['y'], 0.911, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1.5)

    # 组队副本
    close_right_dialog(page)
    clip = {"x": w * 0.7, "y": h * 0.2, "width": w * 0.85, "height": h * 0.62}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                         "./img/zu_dui_fu_ben.png", clip['x'], clip['y'], 0.911, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1.1)

    # 组队挑战
    clip = {"x": w * 0.55, "y": h * 0.5, "width": w * 0.8, "height": h * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                         "./img/zu_dui_fu_ben_zu_dui.png", clip['x'], clip['y'], 0.911, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(1.1)

    # 立即挑战
    clip = {"x": w * 0.5, "y": h * 0.6, "width": w * 0.8, "height": h * 0.835}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                         "./img/zu_dui_fu_ben_t_z.png", clip['x'], clip['y'], 0.911, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(0.75)

    print(f'{user_name} 进入组队副本')
    return True


# 熔炼装备
def rong_lian_zhuang_bei(page, user_name):
    print(f'{user_name} 熔炼装备')
    try:
        page.keyboard.press("Escape")
        time.sleep(0.1)

        # 打开背包
        page.keyboard.press("b")
        func.delay(page, 2)

        # 熔炼选项
        close_right_dialog(page)
        clip = func.get_clip_smart(page, 0.65, 0.25, 0.8, 0.8)
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/bb_ronglian.png", clip['x'], clip['y'], 0.93, False)
        if location is None:
            return False
        page.mouse.click(location[0], location[1])
        func.delay(page, 0.5)

        # 熔炼按钮
        clip = func.get_clip_smart(page, 0.53, 0.45, 0.8, 0.84)
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                      "./img/ronglian.png", clip['x'], clip['y'], 0.93, False)
        if location is None:
            return False
        page.mouse.click(location[0], location[1])
        func.delay(page, 0.25)

        page.keyboard.press("Escape")
        time.sleep(0.1)
    except Exception as e:
        gamelib.log3.logger.error(e)
    return True


# 合成装备
def he_cheng_zhuang_bei(page, user_name, he_cheng_count=20):
    try:
        print(f'{user_name} 合成装备')
        w = func.get_page_w(page)
        h = func.get_page_h(page)

        # 合成
        clip = {"x": w*0.43, "y": h*0.84, "width": w*0.64, "height": h * 0.95}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/hecheng.png", clip['x'], clip['y'], 0.93, False)
        if location is None:
            print(f'{user_name} 未找到合成')
            return False
        page.mouse.click(location[0], location[1])
        time.sleep(1)

        # 点击打造
        close_right_dialog(page)
        page.mouse.click(w * 0.7508, h * 0.389)
        time.sleep(1)

        # 合成按钮
        clip = {"x": w * 0.48, "y": h * 0.62, "width": w * 0.72, "height": h * 0.8}
        hecheng_btn = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/hecheng_btn.png",
                                                      clip['x'], clip['y'], 0.93, False)
        if hecheng_btn is None:
            print(f'{user_name} 未找到合成按钮')
            return False

        for k in range(he_cheng_count):
            page.mouse.click(hecheng_btn[0], hecheng_btn[1])
            time.sleep(0.125)

            # 找合成确定
            clip = {"x": w*0.47, "y": h*0.54, "width": w*0.62, "height": h * 0.68}
            location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/hecheng_ok_btn.png", clip['x'], clip['y'], 0.93, False)
            if location is not None:
                page.mouse.click(location[0], location[1])
                time.sleep(0.125)
                break

        page.keyboard.press("Escape")
        time.sleep(0.1)
    except Exception as e:
        gamelib.log3.logger.error(e)
    return True


# 合成符文、先祖
def he_cheng(page, user_name):
    try:
        print(f'{user_name} 合成')
        w = func.get_page_w(page)
        h = func.get_page_h(page)

        # 合成
        clip = {"x": w*0.43, "y": h*0.84, "width": w*0.64, "height": h * 0.95}
        location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/hecheng.png", clip['x'], clip['y'], 0.93, False)
        if location is None:
            print(f'{user_name} 未找到合成')
            return False
        page.mouse.click(location[0], location[1])
        time.sleep(1)

        # 点击合成
        close_right_dialog(page)
        page.mouse.click(w * 0.7281, h * 0.31)
        time.sleep(1)

        # 合成按钮
        clip = {"x": w * 0.48, "y": h * 0.62, "width": w * 0.72, "height": h * 0.8}
        hecheng_btn = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip), "./img/hecheng_btn.png",
                                                      clip['x'], clip['y'], 0.93, False)
        if hecheng_btn is None:
            print(f'{user_name} 未找到合成按钮')
            return False

        for k in range(8):
            page.mouse.click(hecheng_btn[0], hecheng_btn[1])
            time.sleep(2.1)
        page.keyboard.press("Escape")
        time.sleep(0.1)
    except Exception as e:
        gamelib.log3.logger.error(e)
    return True


# 领取邮件
def ling_qu_email(page, user_name):
    print(f'{user_name} 领取邮件')

    page.keyboard.press("Escape")
    time.sleep(0.2)

    w = func.get_page_w(page)
    h = func.get_page_h(page)

    # 打开邮件
    page.keyboard.press("i")
    time.sleep(1.5)

    # 一键领取
    clip = {"x": w * 0.2, "y": h * 0.6, "width": w * 0.47, "height": h * 0.85}
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                         "./img/email_ling_qu.png", clip['x'], clip['y'], 0.911, False)
    if location is None:
        return False
    page.mouse.click(location[0], location[1])
    time.sleep(0.75)

    # 删除已读
    location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                         "./img/email_delete.png", clip['x'], clip['y'], 0.911, False)
    if location is None:
        return False
    for k in range(3):
        page.mouse.click(location[0], location[1])
        time.sleep(0.75)

    page.keyboard.press("Escape")
    time.sleep(0.19)
    return True


# 扫荡空域
def kong_yu_sao_dang(page, user_name):
    print(f'{user_name} 扫荡空域')

    w = func.get_page_w(page)
    h = func.get_page_h(page)

    close_right_dialog(page)
    # 跨服战场
    clip = {"x": w * 0.801, "y": h * 0.15, "width": w, "height": h * 0.5}
    kua_fu_location = gamelib.find_pic.find_image_in_img(page.screenshot(full_page=False, clip=clip),
                                                         "./img/kuafuzhanchang.png", clip['x'], clip['y'], 0.901, False)
    if kua_fu_location is None:
        return False
    page.mouse.click(kua_fu_location[0], kua_fu_location[1])
    time.sleep(2)

    page.mouse.click(w * 0.361, h * 0.37)
    time.sleep(1)

    page.mouse.click(w * 0.6133, h * 0.782)
    time.sleep(1)

    page.mouse.click(w * 0.5, h * 0.5)
    time.sleep(1)

    page.keyboard.press("Escape")
    time.sleep(0.19)
    return True
