import logging

class log_generator_class:
    @staticmethod
    def log_gen_method():
        log_file = logging.FileHandler(".\\logs\\credkart.log")
        log_format = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        log_file.setFormatter(log_format)
        logger = logging.getLogger()
        logger.addHandler(log_file)
        logger.setLevel(logging.INFO)
        return logger

"""
log levels 

debug
info
warning 
error 
critical 

"""