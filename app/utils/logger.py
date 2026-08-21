import logging

logging.basicConfig(
    level = logging.INFO,
    filename="app.log",
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    force=True
)

logger=logging
logging.info('logger called')




