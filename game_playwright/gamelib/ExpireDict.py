import time


class ExpireDict:
    def __init__(self, ttl_seconds):
        self.ttl = ttl_seconds
        self.data = {}

    def set(self, key, value):
        expire_at = time.time() + self.ttl
        self.data[key] = (value, expire_at)

    def get(self, key):
        value, expire_at = self.data.get(key, (None, 0))
        if time.time() > expire_at:
            self.data.pop(key, None)
            return None
        return value


# store = ExpireDict(ttl_seconds=5)
# store.set("a", 1)
# print(store.get("a"))   # 123
# print(1 == store.get("a"))
# time.sleep(5)
# # 5秒后 store.get("a") → None
# print(store.get("a"))
# print(1 == store.get("a"))
# print('end ---------')