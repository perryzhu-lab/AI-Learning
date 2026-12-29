import time
import asyncio


# 模拟一个 AI 请求
async def mock_request(request_id, delay) -> dict:
    print(f"{request_id}开始")
    await asyncio.sleep(delay)
    print(f"{request_id}结束")
    return {"request_id": request_id, "reply": f"这是请求{request_id}的AI回复"}


# 给单个请求添加超时
async def handle_request(request_id, delay) -> dict:
    try:
        res = await asyncio.wait_for(mock_request(request_id, delay), timeout=3)
        res["status"] = "success"
    except TimeoutError:
        res = {"request_id": request_id, "status": "timeout", "reply": None}
    return res


async def main(requests: list[tuple]):
    coros = []
    for request_id, delay in requests:
        coro = handle_request(request_id, delay)
        coros.append(coro)
    res = await asyncio.gather(*coros)
    print(res)


if __name__ == "__main__":
    requests = [(1, 1), (2, 2), (3, 5), (4, 8), (5, 2)]
    s = time.perf_counter()
    asyncio.run(main(requests))
    e = time.perf_counter()
    print(f"总耗时{e - s}")
