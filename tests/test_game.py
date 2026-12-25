"""What only fencing has: one line, short defenses and long bouts."""
import pytest
from test_duel import QUICK, SLOW, Still, fight

from duel import LIVE, OVER, READY, SET_TIME
from game import Game, Rules


def test_the_piste_and_the_bout():
    assert (Game.SPORT.columns, Game.SPORT.rows) == (15, 1)
    assert (Rules().rounds, Rules().seconds, Rules().target) == (1, 90., 5)
    assert (QUICK.near, QUICK.far) == (1, 2)
    assert (SLOW.near, SLOW.far) == (2, 3)
    assert QUICK.points == SLOW.points == 1


def test_up_and_down_do_nothing():
    game = fight()
    game.hold((0, 1))
    game.update(1)
    assert game.fighters[0].place == Game.SPORT.starts[0]
    assert not game.events and game.state == LIVE


def test_holding_the_key_does_not_make_the_defense_longer():
    game = fight()
    game.set_guard(True)
    game.update(Game.SPORT.guard_time + 0.02)
    assert game.fighters[0].phase == "idle"


def test_five_points_win():
    game = fight(gap=2)
    game.score = [4, 4]
    game.act(1, 0)
    game.update(5)
    assert game.state == OVER and game.winner == 1


def long_bout():
    game = fight(rounds=3, target=15, total=True)
    game.rival = Still()
    return game


def test_in_a_long_bout_the_points_go_on():
    game = long_bout()
    for period in (1, 2):
        game.score, game.clock = [3 * period, 2 * period], 0.0
        game.update(0.02)
        assert game.state == READY and game.round == period + 1
        assert game.score == [3 * period, 2 * period]
        assert game.clock == game.rules.seconds
        assert ("period", period) in game.events
        game.begin()
        game.update(SET_TIME)
    game.clock = 0.0
    game.update(0.02)
    assert game.state == OVER and game.winner == 0


@pytest.mark.parametrize("period", [1, 2, 3])
def test_fifteen_points_end_a_long_bout_at_once(period):
    game = long_bout()
    game.round, game.score = period, [14, 2]
    game.fighters[0].place, game.fighters[1].place = (5, 0), (7, 0)
    game.act(0, 0)
    game.update(5)
    assert game.state == OVER and game.winner == 0
    assert game.score == [15, 2]


def test_a_tied_long_bout_goes_on_until_a_point():
    game = long_bout()
    game.round, game.score, game.clock = 3, [7, 7], 0.0
    game.update(0.02)
    assert game.extra and game.state == READY
    game.begin()
    game.update(SET_TIME)
    game.fighters[0].place, game.fighters[1].place = (5, 0), (7, 0)
    game.act(0, 0)
    game.update(5)
    assert game.state == OVER and game.winner == 0
