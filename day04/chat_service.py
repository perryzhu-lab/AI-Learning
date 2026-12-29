import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from chat import Chat


def mock_ai_reply(content: str, delay: int) -> str:
    time.sleep(delay)
    if content == "帮我写一封邮件":
        raise RuntimeError("模型请求失败")
    reply = f"AI已收到你的请求: {content}"
    return reply


def concurrent_chat(
    tasks: list[tuple[str, str, int]], sessions: dict[str, Chat], max_workers: int
) -> None:
    future_to_user = {}
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        for user_id, content, delay in tasks:
            future = pool.submit(mock_ai_reply, content=content, delay=delay)
            future_to_user[future] = user_id

        for future in as_completed(future_to_user):
            user_id = future_to_user[future]
            try:
                reply = future.result()
                
            except RuntimeError as e:
                print(f"{user_id}请求失败：{e}")
            else:
                chat = sessions[user_id]
                chat.add_message("assistant", reply)
                print(f"{user_id} 回复已生成")



if __name__ == "__main__":
    reply = mock_ai_reply("帮我写一封邮件", 3)
    print(reply)
    print(type(reply))
