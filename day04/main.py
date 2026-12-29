from chat import Chat
from chat_service import concurrent_chat

tasks = [
    ("user_A", "帮我总结一下会议记录", 3),
    ("user_B", "帮我翻译一段英文", 1),
    ("user_C", "帮我写一封邮件", 2),
    ("user_D", "帮我分析销售数据", 4),
    ("user_E", "帮我生成一份周报", 2),
]


def create_sessions(tasks: list[tuple[str, str, int]]) -> dict[str, Chat]:
    sessions = {}
    for user_id, content, delay in tasks:
        # 创建Chat对象
        chat = Chat()
        file_path = f"./day04/data/{user_id}.json"
        try:
            chat.load_from_file(file_path)
        except FileNotFoundError:
            print(f"{user_id}没有历史对话")

        # 添加本次信息
        chat.add_message("user", content)

        # Chat对象存入字典
        sessions[user_id] = chat

    return sessions


def save_sessions(sessions: dict[str, Chat]) -> None:
    for user_id, chat in sessions.items():
        file_path = f"./day04/data/{user_id}.json"
        chat.save_to_file(file_path)
        print(f"{user_id}保存成功")


if __name__ == "__main__":
    sessions = create_sessions(tasks)

    concurrent_chat(tasks, sessions, max_workers=5)

    save_sessions(sessions)  # 新增这一行

    for user_id, chat in sessions.items():
        print(f"========== {user_id} ==========")
        chat.show_history()