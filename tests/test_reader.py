"""The messages and AI answers here are SIMULATED."""
from wcd.reader import read_request

POSTS = {"A1", "B2", "C3"}


def read(answer, message="Move A1 under B2", enabled=True):
    return read_request(message, POSTS, ask=lambda _: answer, enabled=enabled)


def test_good_answer_is_accepted():
    assert read('{"post": "A1", "new_manager": "B2"}') == {"post": "A1", "new_manager": "B2"}


def test_post_not_in_message_is_refused():
    assert read('{"post": "A1", "new_manager": "C3"}') is None


def test_broken_answer_is_refused():
    assert read("sorry, I cannot") is None


def test_kill_switch_stops_the_ai():
    assert read('{"post": "A1", "new_manager": "B2"}', enabled=False) is None
    

def test_more_than_two_posts_goes_to_a_person():
    answer = '{"post": "A1", "new_manager": "B2"}'
    assert read(answer, "Move A1 under B2 and C3 under A1") is None