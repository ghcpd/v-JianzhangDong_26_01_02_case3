from app.main import main


def test_main_runs():
    assert main(run_demo=True) == 0
