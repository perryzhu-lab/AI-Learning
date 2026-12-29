import time
import asyncio


async def mock_request(request_id, delay):
    print(f"{request_id}开始")
    await asyncio.sleep(delay)
    print(f"{request_id}结束")
    return {"request_id": request_id, "reply": f"这是请求{request_id}的AI回复"}


async def main():
    coro = mock_request(1, 2)
    print(type(coro))
    result = await coro
    print(result)


if __name__ == "__main__":
    start = time.perf_counter()

    asyncio.run(main())

    end = time.perf_counter()

    print(f"总耗时：{end - start:.2f}秒")
