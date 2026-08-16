import logging

formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
app_logger=logging.getLogger(__name__)
app_logger.setLevel(logging.DEBUG)

afh=logging.FileHandler("logger/logs.log")
afh.setLevel(logging.DEBUG)
afh.setFormatter(formatter)
if not app_logger.handlers:
    app_logger.addHandler(afh)