import asyncio
import httpx
import time


async def fetch(url):
    async with httpx.AsyncClient(trust_env=False, timeout=5) as client:
        s = time.perf_counter()
        try:
            response = await client.get(url)
            response.raise_for_status()
            print(f"请求成功,状态码{response.status_code}")
        except httpx.TimeoutException:
            print("请求失败,请求超时")
        except httpx.HTTPStatusError as e:
            print(f"请求失败,状态码{e.response.status_code}")
        except httpx.RequestError as e:
            print(f"请求失败,异常类型{type(e).__name__}")
        finally:
            e = time.perf_counter()
            duration = e - s
            print(f"请求耗时：{duration * 1000:.2f} 毫秒")


if __name__ == "__main__":
    url = "http://127.0.0.1:8000"
    asyncio.run(fetch(url))
