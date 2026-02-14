import asyncio
import logging

from aiohttp import web

from whatsapp_webhook import WA_SERVER_PORT, create_app

logging.basicConfig(
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    level=logging.INFO,
)
log = logging.getLogger(__name__)


async def main() -> None:
    app = create_app()
    runner = web.AppRunner(app)
    await runner.setup()
    await web.TCPSite(runner, "0.0.0.0", WA_SERVER_PORT).start()
    log.info("WhatsApp bot listening on port %d", WA_SERVER_PORT)
    await asyncio.Event().wait()


if __name__ == "__main__":
    asyncio.run(main())
