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

    assert app.is_running is False

    app.start()

    assert app.is_running is True

    app.stop()

    assert app.is_running is False

def test_start_returns_true():
    app = OrbitApp()

    result = app.start()

    assert result is True


def test_start_returns_false_if_already_running():
    app = OrbitApp()

    app.start()
    result = app.start()

    assert result is False


def test_stop_returns_true():
    app = OrbitApp()

    app.start()
    result = app.stop()

    assert result is True


def test_stop_returns_false_if_already_stopped():
    app = OrbitApp()

    result = app.stop()

    assert result is False
