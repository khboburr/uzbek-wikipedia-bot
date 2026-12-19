import importlib.util
import os
from pathlib import Path


def load_bot(tmp_path):
    os.environ["DB_PATH"] = str(tmp_path / "test.db")
    spec = importlib.util.spec_from_file_location("bot", Path(__file__).resolve().parent / "bot.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_loads(tmp_path):
    bot = load_bot(tmp_path)
    assert callable(bot.find_article)
