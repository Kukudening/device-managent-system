# 从 fastapi 库中导入 FastAPI 类
from fastapi import FastAPI

# 创建一个 FastAPI 实例（这就是我们的 Web 应用）
app = FastAPI()

# 定义一个路由（Route）：当有人访问网站根目录 "/" 时，执行下面的函数
@app.get("/")
def read_root():
    # 返回一个简单的字典
    return {"msg": "Hello World", "status": "success"}

# 再定义一个路由，用来测试路径参数
@app.get("/users/{user_id}")
def read_user(user_id: int):
    return {"user_id": user_id, "name": "Test User"}
