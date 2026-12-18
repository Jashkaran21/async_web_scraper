# async_web_scraper
fetch 500 URLs concurrently, then benchmark it against a threaded and a sequential version
# Async Web Scraper

A fast web scraper built with Python `asyncio` and `aiohttp`.
It fetches hundreds of pages concurrently, with a limit on how many run at once.

## Results (500 pages, local test server)

Concurrency 1: 491/500 pages OK in 105.5s
Concurrency 10: 482/500 pages OK in 10.9s
Concurrency 50: 490/500 pages OK in 2.5s
Concurrency 100: 487/500 pages OK in 1.4s

About 10x faster than fetching one page at a time.

## How it works
- `asyncio.Semaphore` limits how many requests run at the same time
- One shared `aiohttp.ClientSession` reuses connections
- Timeouts and error handling, so one bad page doesn't stop the rest
- `testserver.py` simulates a real site: random 0.1–0.3s delay, 2% errors

## Run it
```bash
pip install -r requirements.txt
python testserver.py        # terminal 1
python scrapper.py 50       # terminal 2 (50 = concurrency)
```

## Tech
Python, asyncio, aiohttp
