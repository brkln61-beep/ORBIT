from core.logger import setup_logger


class OrbitApp:

    def __init__(self):
        self._is_running = False
        self._start_count = 0
        self.logger = setup_logger()

    @property
    def is_running(self):
        return self._is_running

    @property
    def start_count(self):
        return self._start_count


    def start(self):
        if self.is_running:
            print("ORBIT уже запущен")
            return False


        self._is_running = True
        self._start_count += 1
        self.logger.info("ORBIT запущен")
        print(f"Количество запусков: {self.start_count}")
        print("ORBIT запущен!")
        return True

    def stop(self):
        if not self.is_running:
            print("ORBIT уже остановлен!")
            return False

        self._is_running = False
        self.logger.info("ORBIT остановлен")
        print("ORBIT остановлен!")
        return True

    def status(self):
        return self.is_running

    def get_start_count(self):
        return self.start_count


