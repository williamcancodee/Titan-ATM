import logging

def setup_logger(logfile="atm.log"):
    logging.basicConfig(filename=logfile,
                        level=logging.INFO,
                        format="%(asctime)s - %(levelname)s - %(message)s")

def log_info(msg):
    logging.info(msg)

def log_error(msg):
    logging.error(msg)
