import asyncio
from chat import Chat


# 模拟AI回复
async def mock_ai_reply(content: str, delay: int) -> str:
    if content == "模拟请求失败":
        raise RuntimeError("模型请求失败")
    await asyncio.sleep(delay)
    return f"AI已收到你的请求: {content}"


# 处理单个用户请求
async def handle_request(
    user_id: str, content: str, delay: int, semaphore: asyncio.Semaphore, timeout: float
) -> dict:
    async with semaphore:
        try:
            reply = await asyncio.wait_for(mock_ai_reply(content, delay), timeout)
            return {"user_id": user_id, "status": "success", "reply": reply}
        except TimeoutError:
            return {"user_id": user_id, "status": "timeout", "reply": None}
        except RuntimeError:
            return {"user_id": user_id, "status": "error", "reply": None}


# 批量并发处理用户请求
async def concurrent_chat(
    tasks: list[tuple[str, str, int]],
    sessions: dict[str, Chat],
    max_workers: int,
    timeout: float,
) -> dict:
    semaphore = asyncio.Semaphore(max_workers)

    coros = []
    for user_id, content, delay in tasks:
        coro = handle_request(user_id, content, delay, semaphore, timeout)
        coros.append(coro)

    results = await asyncio.gather(*coros)
    success_count = 0
    timeout_count = 0
    error_count = 0
    for result in results:
        user_id = result["user_id"]
        reply = result["reply"]
        status = result["status"]
        if status == "success":
            success_count += 1
            chat = sessions[user_id]
            chat.add_message("assistant", reply)
            print(f"{user_id}请求成功")
        elif status == "timeout":
            # 打印超时提示
            timeout_count += 1
            print(f"{user_id}请求超时")
        elif status == "error":
            # 打印失败提示
            error_count += 1
            print(f"{user_id}请求失败")
    return {
        "total": len(results),
        "success": success_count,
        "timeout": timeout_count,
        "error": error_count,
    }
