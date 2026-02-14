from pathlib import Path

from bell.main_agent import run
from bell.memory.memory_manager import DB_PATH


def test_run_creates_memory_db() -> None:
    task_id = run(goal="test", max_steps=2)
    assert task_id
    assert Path(DB_PATH).exists()
