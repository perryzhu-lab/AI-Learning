import asyncio
import time
from pathlib import Path
from chat import Chat
from chat_service import concurrent_chat


# 聊天记录保存目录
DATA_DIR = Path(__file__).resolve().parent / "data"
DATA_DIR.mkdir(exist_ok=True)


# 模拟五个用户的请求
tasks = [
    ("user_A", "帮我总结一下会议记录", 1),
    ("user_B", "帮我翻译一段英文", 2),
    ("user_C", "帮我写一封邮件", 5),
    ("user_D", "帮我分析销售数据", 1),
    ("user_E", "帮我生成一份周报", 2),
]


# 创建用户会话
def create_sessions(tasks: list[tuple[str, str, int]]) -> dict[str, Chat]:
    sessions = {}

    for user_id, content, delay in tasks:
        chat = Chat()

        file_path = DATA_DIR / f"{user_id}.json"

        try:
            chat.load_from_file(str(file_path))
        except FileNotFoundError:
            print(f"{user_id}没有历史对话")

        chat.add_message("user", content)

        sessions[user_id] = chat

    return sessions


# 保存用户会话
def save_sessions(sessions: dict[str, Chat]) -> None:
    for user_id, chat in sessions.items():
        file_path = DATA_DIR / f"{user_id}.json"

        chat.save_to_file(str(file_path))

        print(f"{user_id}保存成功")


if __name__ == "__main__":
    sessions = create_sessions(tasks)

    start = time.perf_counter()

    status = asyncio.run(concurrent_chat(tasks, sessions, 2, 3))

    end = time.perf_counter()

    print(f"请求总数：{status['total']}")
    print(f"成功数：{status['success']}")
    print(f"超时数：{status['timeout']}")
    print(f"失败数：{status['error']}")
    print(f"总耗时：{end - start:.2f}秒")

    save_sessions(sessions)

    for user_id, chat in sessions.items():
        print(f"========== {user_id} ==========")
        chat.show_history()
