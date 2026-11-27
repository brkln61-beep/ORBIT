from core.app import OrbitApp


def test_initial_state():
    app = OrbitApp()

    assert app.is_running is False
    assert app.start_count == 0

def test_start_app():
    app = OrbitApp()

    app.start()

    assert app.is_running is True
    assert app.start_count == 1

def test_start_already_running():
    app = OrbitApp()

    app.start()
    app.start()

    assert app.is_running is True
    assert app.start_count == 1

def test_stop_app():
    app = OrbitApp()

    app.start()
    app.stop()

    assert app.is_running is False
    assert app.start_count == 1

def test_stop_already_stopped():
    app = OrbitApp()

    app.stop()

    assert app.is_running is False
    assert app.start_count == 0

def test_restart_app():
    app = OrbitApp()

    app.start()
    app.stop()
    app.start()

    assert app.is_running is True
    assert app.start_count == 2

def test_status():
    app = OrbitApp()

    assert app.status() is False

    app.start()

    assert app.status() is True

    app.stop()

    assert app.status() is False