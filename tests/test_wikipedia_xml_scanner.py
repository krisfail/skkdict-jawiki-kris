from bin.scanner import WikipediaXmlScanner


def scan(tmp_path, text):
    filename = tmp_path / "grepped.txt"
    filename.write_text(text, encoding="utf-8")
    return list(WikipediaXmlScanner().scan(filename))


def test_drops_only_the_article_title_when_bilateral_infobox_is_present(tmp_path):
    entries = scan(
        tmp_path,
        "<title>日本とシンガポールの関係</title>\n"
        "{{Infobox Bilateral relations|Japan|Singapore}}\n"
        "'''日本とシンガポールの関係'''（にほんとシンガポールのかんけい）では、'''日本'''（にほん）を扱う。\n"
        "<title>次の記事</title>\n",
    )

    assert entries == [("日本とシンガポールの関係", "日本", "にほん")]


def test_drops_title_even_when_infobox_follows_the_lead(tmp_path):
    entries = scan(
        tmp_path,
        "<title>ウクライナとジョージアの関係</title>\n"
        "'''ウクライナとジョージアの関係'''（ウクライナとジョージアのかんけい）を説明する。\n"
        "{{Infobox bilateral relations|Ukraine|Georgia}}\n"
        "<title>次の記事</title>\n",
    )

    assert entries == []


def test_drops_title_when_bilateral_template_is_used(tmp_path):
    entries = scan(
        tmp_path,
        "<title>サウジアラビアと韓国の関係</title>\n"
        "{{Bilateral|サウジアラビアと韓国の|Saudi Arabia|South Korea}}\n"
        "'''サウジアラビアと韓国の関係'''（サウジアラビアとかんこくのかんけい）\n",
    )

    assert entries == []


def test_drops_relation_alias_but_keeps_other_words(tmp_path):
    entries = scan(
        tmp_path,
        "<title>中華民国とパラグアイの関係</title>\n"
        "{{Infobox Bilateral relations}}\n"
        "'''台湾とパラグアイの関係'''（たいわんとパラグアイのかんけい）と、'''首都'''（しゅと）。\n"
        "'''根と係数の関係'''（こんとけいすうのかんけい）\n",
    )

    assert entries == [("中華民国とパラグアイの関係", "首都", "しゅと"), ("中華民国とパラグアイの関係", "根と係数の関係", "こんとけいすうのかんけい")]


def test_keeps_the_same_title_without_a_bilateral_infobox(tmp_path):
    entries = scan(
        tmp_path,
        "<title>根と係数の関係</title>\n'''根と係数の関係'''（こんとけいすうのかんけい）である。\n<title>次の記事</title>\n",
    )

    assert entries == [("根と係数の関係", "根と係数の関係", "こんとけいすうのかんけい")]


def test_other_infobox_does_not_drop_a_work_title(tmp_path):
    entries = scan(
        tmp_path,
        "<title>ぼくたちの関係</title>\n{{Infobox animanga/Header}}\n'''ぼくたちの関係'''（ぼくたちのかんけい）という漫画。\n<title>次の記事</title>\n",
    )

    assert entries == [("ぼくたちの関係", "ぼくたちの関係", "ぼくたちのかんけい")]


def test_already_scannable_infobox_line_keeps_its_other_candidates(tmp_path):
    entries = scan(
        tmp_path,
        "<title>日本とシンガポールの関係</title>\n"
        "{{Infobox bilateral relations|note=('''偽候補'''（にせこうほ）)}}\n"
        "'''日本とシンガポールの関係'''（にほんとシンガポールのかんけい）\n"
        "<title>次の記事</title>\n",
    )

    assert entries == [("日本とシンガポールの関係", "偽候補", "にせこうほ")]


def test_infobox_does_not_remove_unrelated_article_title(tmp_path):
    entries = scan(
        tmp_path,
        "<title>別の題名</title>\n{{Infobox 両国関係}}\n'''別の題名'''（べつのだいめい）\n",
    )

    assert entries == [("別の題名", "別の題名", "べつのだいめい")]


def test_does_not_match_a_different_template_with_a_similar_name(tmp_path):
    entries = scan(
        tmp_path,
        "<title>根と係数の関係</title>\n{{Infobox bilateral relationship}}\n'''根と係数の関係'''（こんとけいすうのかんけい）\n",
    )

    assert entries == [("根と係数の関係", "根と係数の関係", "こんとけいすうのかんけい")]
