from runpy import run_path


preproc = run_path("bin/makedict.py")["preproc"]


def test_discography_meta_pages():
    entries = {
        "あらしのでぃすこぐらふぃ": ["嵐のディスコグラフィ"],
        "がくとのでぃすこぐらふぃ": ["GACKTのディスコグラフィ"],
        "あらし": ["嵐"],
        "でぃすこぐらふぃ": ["ディスコグラフィ"],
    }
    result = preproc(entries, {})
    assert result["あらしのでぃすこぐらふぃ"] == []
    assert result["がくとのでぃすこぐらふぃ"] == []
    assert result["あらし"] == ["嵐"]
    assert result["でぃすこぐらふぃ"] == ["ディスコグラフィ"]
