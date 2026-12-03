from runpy import run_path


preproc = run_path("bin/makedict.py")["preproc"]


def test_list_table_meta_pages():
    entries = {
        "せかいのくにいちらんひょう": ["世界の国一覧表"],
        "すいこでんひゃくはっせいいちらんひょう": ["水滸伝百八星一覧表"],
        "いちらんひょう": ["一覧表"],
        "ひょう": ["表"],
    }
    result = preproc(entries, {})
    assert result["せかいのくにいちらんひょう"] == []
    assert result["すいこでんひゃくはっせいいちらんひょう"] == []
    assert result["いちらんひょう"] == ["一覧表"]
    assert result["ひょう"] == ["表"]
