import time
import asyncio


async def mock_request(request_id, delay):
    print(f"{request_id}开始")
    await asyncio.sleep(delay)
    print(f"{request_id}结束")
    return {"request_id": request_id, "reply": f"这是请求{request_id}的AI回复"}


async def main(requests: list[tuple]):
    coros = []

    for request_id, delay in requests:
        coro = mock_request(request_id, delay)
        coros.append(coro)

    result = await asyncio.gather(*coros)
    print(result)


if __name__ == "__main__":
    requests = [(1, 3), (2, 1), (3, 4), (4, 2), (5, 2)]
    s = time.perf_counter()
    asyncio.run(main(requests))
    e = time.perf_counter()
    print(f"总耗时{e - s}")
