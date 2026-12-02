from core.logger import setup_logger


class OrbitApp:

    def __init__(self):
        self._is_running = False
        self._start_count = 0
        self._logger = setup_logger()

    @property
    def is_running(self):
        return self._is_running

    @property
    def start_count(self):
        return self._start_count


    def start(self):
        if self.is_running:
            return False


        self._is_running = True
        self._start_count += 1
        self._logger.info("ORBIT запущен")
        return True

    def stop(self):
        if not self.is_running:
            return False

        self._is_running = False
        self._logger.info("ORBIT остановлен")          
        return True



