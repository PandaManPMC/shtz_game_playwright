

zs_boss_arr = ['2600', '2700', '2800', '2900', '3000']


def get_zs_boss_arr(user_name: str):
    return zs_boss_arr


GAME_URL_67 = "https://game.37.com/play.php?game_id=1169&sid=67"
GAME_URL_75 = "https://game.37.com/play.php?game_id=1169&sid=75"


def get_game_url(user_name: str):
    if user_name.startswith("huabu"):  # 芍药小号
        return GAME_URL_75
    # 默认 67 服
    return GAME_URL_67


users = [
    # ['username', '']
    ['samxu88', '8184487']
]


def get_user(index):
    return users[index]

def get_user_pwd(username):
    for user in users:
        if user[0] == username:
            return user[1]
