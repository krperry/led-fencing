"""Keys, sounds and words that only fencing has."""
import numpy as np
import pygame
from helpers import heard, run_for
from test_bout import app, go, press                           # noqa: F401

from duel import OVER
from game import Rules
from sounds import presence


def test_the_ring_gets_higher_as_the_gap_closes(app):          # noqa: F811
    for gap in (9, 5, 2):
        go(app, gap=gap)
        run_for(app, 1.6)
        assert heard(app, "presence")[-1][2] == gap
    notes = []
    for gap in range(1, 15):                 # the strongest note in each
        wave = presence(gap, 0)
        notes.append(abs(np.fft.rfft(wave, 44100)).argmax())
    assert notes == sorted(notes, reverse=True)
    assert len(set(notes)) == 14


def test_the_gap_can_be_asked_for(app):                        # noqa: F811
    go(app, gap=3)
    press(app, pygame.K_l)
    assert app.spoken[-1] == ("Ada Lantern: 3 columns right. In reach of "
                              "your long touch only. You are in column 7 of "
                              "15.")


def test_q_goes_down_and_w_goes_up(app):                       # noqa: F811
    go(app, advanced=True)
    app.game.fighters[0].zone = 1
    press(app, pygame.K_w)
    assert app.zone_name(app.game.fighters[0].zone) == "upper"
    press(app, pygame.K_w)
    run_for(app, 0.2)
    press(app, pygame.K_q)
    run_for(app, 0.2)
    press(app, pygame.K_q)
    assert app.zone_name(app.game.fighters[0].zone) == "lower"
    app.draw()


def test_a_long_bout_tells_its_periods(app):                   # noqa: F811
    app.chosen["Length"] = "15 points, three periods"
    rules = app.custom_rules()
    assert (rules.rounds, rules.target, rules.total) == (3, 15, True)
    app.start(rules, seed=1)
    go(app)
    app.game.score, app.game.clock = [4, 6], 0.0
    run_for(app, 1.6)
    assert app.spoken[-1] == ("Period 1 is over. 4 to 6. Press Space for "
                              "period 2.")
    assert app.score_text() == "You 4, Ada Lantern 6. Period 2 of 3."
    go(app)
    app.game.round, app.game.score = 3, [9, 6]
    app.game.tally[0].points, app.game.tally[1].points = 9, 6
    app.game.clock = 0.0
    run_for(app, 1.8)
    assert app.game.state == OVER
    assert app.spoken[-1].startswith("You win the match! 9 points to 6.")


def test_the_custom_bout(app):                                 # noqa: F811
    app.chosen.update({
        "Difficulty": "challenging", "Opponent": "Vera Hollow",
        "Moves": "advanced", "Seconds in a period": "60"})
    assert app.custom_rules() == Rules("challenging", 2, True, 1, 60.0)
