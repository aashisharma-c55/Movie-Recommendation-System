def test_movie_title():
    title = "Inception"
    assert title == "Inception"


def test_movie_rating():
    rating = 8.8
    assert rating > 0
    assert rating <= 10
