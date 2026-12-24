import os

import pytest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
pygame = pytest.importorskip("pygame")

from connect4.ui import BOARD_X, BOARD_Y, CELL, App  # noqa: E402


def test_screen_runs_a_full_turn_without_a_display():
    app = App()
    app.handle_click((BOARD_X + 3 * CELL + CELL // 2, BOARD_Y + 10))  # human drops in column 4
    for _ in range(600):
        app.update()
        app.draw()
        if not app.anim and not app.ai_due and app.session.last_ai_move:
            break
    assert app.session.last_ai_move is not None
    assert app.session.turn == app.session.HUMAN
    pygame.quit()


def test_difficulty_and_new_game_buttons_work():
    app = App()
    app.handle_click(app.buttons["hard"].center)
    assert app.session.difficulty == "hard"
    app.handle_click(app.new_button.center)
    assert app.session.last_ai_move is None
    pygame.quit()
