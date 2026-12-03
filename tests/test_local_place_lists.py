from janome.tokenizer import Tokenizer

from jawiki.post_validate import PostValidator


def test_local_place_lists():
    validator = PostValidator(Tokenizer("user_simpledic.csv", udic_type="simpledic", udic_enc="utf8"))
    assert validator.post_validate("新宿区の町名", "しんじゅくくのちょうめい") is not None
    assert validator.post_validate("池田市の地名", "いけだしのちめい") is not None
    assert validator.post_validate("新宿区", "しんじゅくく") is None
    assert validator.post_validate("地名", "ちめい") is None
