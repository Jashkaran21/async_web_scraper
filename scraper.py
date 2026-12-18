import asyncio
import sys
import time
import aiohttp

URLS = [f"http://localhost:8080/page/{i}" for i in range(1, 501)]
LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 50   # how many at once

async def fetch(session, sem, url):
    async with sem:                      # only LIMIT requests run at a time
        try:
            async with session.get(url) as resp:
                if resp.status != 200:
                    return url, None
                return url, await resp.text()
        except Exception:
            return url, None

async def main():
    sem = asyncio.Semaphore(LIMIT)
    timeout = aiohttp.ClientTimeout(total=10)
    start = time.perf_counter()

    async with aiohttp.ClientSession(timeout=timeout) as session:
        tasks = [fetch(session, sem, url) for url in URLS]
        results = await asyncio.gather(*tasks)

    took = time.perf_counter() - start
    ok = sum(1 for _, html in results if html)
    print(f"Concurrency {LIMIT}: {ok}/{len(URLS)} pages OK in {took:.1f}s")

asyncio.run(main())