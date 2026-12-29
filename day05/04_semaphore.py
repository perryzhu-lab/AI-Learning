import asyncio
import time


async def mock_request(request_id, delay, semaphore):
    async with semaphore:
        print(f"{request_id}开始")
        await asyncio.sleep(delay)
        print(f"{request_id}结束")

    return {"request_id": request_id, "reply": f"这是请求{request_id}的AI回复"}


async def main(requests):
    # 创建共享信号量，限制并发数量为2
    semaphore = asyncio.Semaphore(2)
    # 创建协程对象列表，记得传递信号量
    coros = []
    for request_id, delay in requests:
        coro = mock_request(request_id, delay, semaphore)
        coros.append(coro)
    # 使用 gather 并发执行
    res = await asyncio.gather(*coros)
    # 打印结果
    print(res)


if __name__ == "__main__":
    requests = [(1, 1), (2, 2), (3, 5), (4, 8), (5, 2)]
    s = time.perf_counter()
    asyncio.run(main(requests))
    e = time.perf_counter()
    print(f"总耗时{e - s}")
