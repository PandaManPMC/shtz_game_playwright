
import threading
import tkinter as tk

import app_const
import gamelib
import my_data
import shanhetuzhiv2
import shanhetuzhiv2_shuatu
from gamelib import log3
import shanhetuzhiv2_rc

# 全局UI控制锁
LOCK_GLOBAL_UI = threading.Lock()


def root_click(event):
    widget = event.widget

    # 点击的是 Entry，则让 Tk 自己处理，不抢焦点
    if isinstance(widget, tk.Entry):
        return

    root.focus_set()


def on_closing():
    log3.console("关闭所有线程，确保程序完全退出")
    root.destroy()


def toggle_topmost():
    global topmost
    topmost = not topmost
    if topmost:
        root.attributes('-topmost', True)
        btn_topmost.config(text="取消置顶")
    else:
        root.attributes('-topmost', False)
        btn_topmost.config(text="窗口置顶")


def run_chrome(event=None):
    with LOCK_GLOBAL_UI:
        shanhetuzhiv2.is_run_chrome = not shanhetuzhiv2.is_run_chrome
        gamelib.log3.console(f"shanhetuzhiv2.is_run_chrome={shanhetuzhiv2.is_run_chrome}")
        if shanhetuzhiv2.is_run_chrome:
            value = entry_chrome_arg.get()
            btn_run_chrome.config(bg="red")
            t = threading.Thread(target=shanhetuzhiv2.run_chrome, args=("", value), daemon=True)
            t.start()
        else:
            shanhetuzhiv2.chrome_task_queue.put(None)
            btn_run_chrome.config(bg="white")


def chrome_screenshot():
    threading.Thread(target=shanhetuzhiv2.chrome_screenshot, args=(), daemon=True).start()


def run_shuatu(event=None):
    with LOCK_GLOBAL_UI:
        shanhetuzhiv2_shuatu.is_run_shuatu = True
        user_name = entry_username.get()
        pwd = entry_pwd.get()
        btn_run_shuatu.config(bg="red")

        first_map = entry_first_map.get()
        if first_map.isdigit():
            first_map = int(first_map)
        else:
            return
        last_map = entry_last_map.get()
        if last_map.isdigit():
            last_map = int(last_map)
        else:
            return

        suiji_time = entry_suiji_time.get()
        if suiji_time.isdigit():
            suiji_time = int(suiji_time)
        else:
            return

        floor = entry_floor.get()
        if floor.isdigit():
            floor = int(floor)
        else:
            return

        t = threading.Thread(target=shanhetuzhiv2_shuatu.run_shuatu, args=(user_name, pwd, first_map, last_map, suiji_time, floor), daemon=True)
        t.start()


def run_shua_richang(event=None):
    with LOCK_GLOBAL_UI:
        shanhetuzhiv2_rc.is_run_richang = True
        btn_run_shua_richang.config(bg="red")
        log3.console(f"shanhetuzhiv2_rc.is_run_richang={shanhetuzhiv2_rc.is_run_richang}")

        user_name = entry_username.get()
        pwd = entry_pwd.get()

        t = threading.Thread(target=shanhetuzhiv2_rc.run_shua_richang, args=(user_name, pwd), daemon=True)
        t.start()


def stop_script():
    shanhetuzhiv2_rc.is_run_richang = False
    shanhetuzhiv2_shuatu.is_run_shuatu = False


def on_mouse_wheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


# 窗口置顶
topmost = False

if __name__ == "__main__":

    # 创建 Tkinter GUI
    root = tk.Tk()
    root.title(app_const.APP_NAME)

    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()

    root.geometry(f'{app_const.WINDOW_GEOMETRY}+{int(screen_w*0.75)}+{int(screen_h*0.2)}')  # 调整窗口大小

    root.attributes('-alpha', 0.96)
    root.protocol("WM_DELETE_WINDOW", on_closing)
    # root.attributes("-topmost", topmost)

    # 创建一个画布和滚动条
    canvas = tk.Canvas(root)
    scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas)

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    # 布局滚动条和画布
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    # 绑定鼠标滚轮事件
    canvas.bind_all("<MouseWheel>", on_mouse_wheel)

    # 默认用户
    def_user = my_data.get_user(0)

    # frame 第一排按钮
    label = tk.Label(scrollable_frame, text=f"严正声明：窗口大小 {app_const.screen_w} * {app_const.screen_h} {app_const.screen_info}\n",
                     fg="red", anchor='w', justify='left')
    label.pack(fill='x', pady=1)

    frame = tk.Frame(scrollable_frame)
    frame.pack(pady=5, anchor='w', fill='x')

    btn_topmost = tk.Button(frame, text="窗口置顶", width=14, height=1, command=toggle_topmost)
    btn_topmost.pack(side=tk.LEFT, padx=5)

    fun_frame_q_h0 = tk.Frame(scrollable_frame)
    fun_frame_q_h0.pack(pady=5, side=tk.TOP, fill="x", anchor="w")

    entry_chrome_arg = tk.Entry(fun_frame_q_h0, width=12)
    entry_chrome_arg.pack(side=tk.LEFT, padx=5)
    entry_chrome_arg.pack_configure(ipady=3)
    entry_chrome_arg.insert(0, def_user[0])

    btn_run_chrome = tk.Button(fun_frame_q_h0, text="启动chrome", width=12, height=1, command=run_chrome)
    btn_run_chrome.pack(side=tk.LEFT, padx=5)

    btn_chrome_screenshot = tk.Button(fun_frame_q_h0, text="截图", width=8, height=1, command=chrome_screenshot)
    btn_chrome_screenshot.pack(side=tk.LEFT, padx=5)

    fun_frame_q_h1 = tk.Frame(scrollable_frame)
    fun_frame_q_h1.pack(pady=5, side=tk.TOP, fill="x", anchor="w")

    fun_frame_q_h2_config = tk.Frame(scrollable_frame)
    fun_frame_q_h2_config.pack(pady=10, side=tk.TOP, fill="x", anchor="w")

    label_first_map = tk.Label(fun_frame_q_h2_config, text="开始：")
    label_first_map.pack(side=tk.LEFT)

    entry_first_map = tk.Entry(fun_frame_q_h2_config, width=3)
    entry_first_map.pack(side=tk.LEFT, padx=10)
    entry_first_map.pack_configure(ipady=3)
    entry_first_map.insert(0, "70")

    label_first_map = tk.Label(fun_frame_q_h2_config, text="结束：")
    label_first_map.pack(side=tk.LEFT)

    entry_last_map = tk.Entry(fun_frame_q_h2_config, width=3)
    entry_last_map.pack(side=tk.LEFT, padx=10)
    entry_last_map.pack_configure(ipady=3)
    entry_last_map.insert(0, "50")

    label_first_map = tk.Label(fun_frame_q_h2_config, text="随机时间：")
    label_first_map.pack(side=tk.LEFT)

    entry_suiji_time = tk.Entry(fun_frame_q_h2_config, width=3)
    entry_suiji_time.pack(side=tk.LEFT, padx=10)
    entry_suiji_time.pack_configure(ipady=3)
    entry_suiji_time.insert(0, "4")

    label_floor_map = tk.Label(fun_frame_q_h2_config, text="楼层：")
    label_floor_map.pack(side=tk.LEFT)

    entry_floor = tk.Entry(fun_frame_q_h2_config, width=3)
    entry_floor.pack(side=tk.LEFT, padx=10)
    entry_floor.pack_configure(ipady=3)
    entry_floor.insert(0, "5")

    fun_frame_q_h2 = tk.Frame(scrollable_frame)
    fun_frame_q_h2.pack(pady=10, side=tk.TOP, fill="x", anchor="w")

    label_first_map = tk.Label(fun_frame_q_h2, text="用户名：")
    label_first_map.pack(side=tk.LEFT)

    entry_username = tk.Entry(fun_frame_q_h2, width=10)
    entry_username.pack(side=tk.LEFT, padx=10)
    entry_username.pack_configure(ipady=3)
    entry_username.insert(0, def_user[0])

    label_first_map = tk.Label(fun_frame_q_h2, text="密码：")
    label_first_map.pack(side=tk.LEFT)

    entry_pwd = tk.Entry(fun_frame_q_h2, width=10)
    entry_pwd.pack(side=tk.LEFT, padx=10)
    entry_pwd.pack_configure(ipady=3)
    entry_pwd.insert(0, def_user[1])

    fun_frame_q_h3 = tk.Frame(scrollable_frame)
    fun_frame_q_h3.pack(pady=10, side=tk.TOP, fill="x", anchor="w")

    btn_run_shuatu = tk.Button(fun_frame_q_h3, text="随机刷图", width=8, height=1, command=run_shuatu)
    btn_run_shuatu.pack(side=tk.LEFT, padx=9)

    btn_run_shua_richang = tk.Button(fun_frame_q_h3, text="开刷日常", width=9, height=1, command=run_shua_richang)
    btn_run_shua_richang.pack(side=tk.LEFT, padx=10)

    btn_run_stop_script = tk.Button(fun_frame_q_h3, text="停止", width=9, height=1, command=stop_script)
    btn_run_stop_script.pack(side=tk.LEFT, padx=10)

    root.bind("<Button-1>", root_click)
    # app.start_release_job()
    root.mainloop()
