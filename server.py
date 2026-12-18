import asyncio
from aiohttp import web


async def page(request):
    n = request.match_info["n"]
    await asyncio.sleep(0.2)
    html = f"<html><head><title>Article {n}</title></head><body>{'word ' * 200}</body></html>"
    return web.Response(text=html, content_type="text/html")


app = web.Application()
app.router.add_get("/page/{n}", page)

if __name__ == "__main__":
    web.run_app(app, port=8080)