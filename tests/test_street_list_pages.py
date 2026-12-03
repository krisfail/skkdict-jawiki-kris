from janome.tokenizer import Tokenizer

from jawiki.post_validate import PostValidator


def test_street_list_pages():
    validator = PostValidator(Tokenizer("user_simpledic.csv", udic_type="simpledic", udic_enc="utf8"))
    assert validator.post_validate("札幌市内の通り", "さっぽろしないのとおり") is not None
    assert validator.post_validate("札幌市", "さっぽろし") is None
