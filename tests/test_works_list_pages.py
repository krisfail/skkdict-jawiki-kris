from janome.tokenizer import Tokenizer

from jawiki.post_validate import PostValidator


def test_works_list_pages():
    validator = PostValidator(Tokenizer("user_simpledic.csv", udic_type="simpledic", udic_enc="utf8"))
    assert validator.post_validate("ビートルズの作品", "びーとるずのさくひん") is not None
    assert validator.post_validate("作品", "さくひん") is None
    assert validator.post_validate("ビートルズ", "びーとるず") is None
