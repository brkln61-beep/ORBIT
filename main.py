from config import APP_NAME, DEBUG, VERSION
from core.app import OrbitApp


def main():
    app = OrbitApp()
    
    print(f"Запуск приложения: {APP_NAME}")
    print(f"Версия: {VERSION}")
    print(f"Режим отладки: {DEBUG}")

    app.start()
    app.stop()
    app.start()

    print(app.get_start_count())


if __name__ == "__main__":
    main()