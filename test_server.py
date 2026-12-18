import asyncio
import random
from aiohttp import web

async def page(request):
    page_id = request.match_info["id"]
    await asyncio.sleep(random.uniform(0.1, 0.3))   # pretend network delay

    if random.random() < 0.02:                       # 2% of pages fail, like real life
        return web.Response(status=500)

    html = f"<html><title>Page {page_id}</title><h1>Item {page_id}</h1></html>"
    return web.Response(text=html, content_type="text/html")

app = web.Application()
app.add_routes([web.get("/page/{id}", page)])
web.run_app(app, port=8080)