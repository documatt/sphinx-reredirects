from unittest.mock import Mock

from sphinx_reredirects import Reredirects


def grab(redirects, docs):
    sphinx_mock = Mock()
    sphinx_mock.config.redirects = redirects
    sphinx_mock.config.redirect_html_template_file = None
    sphinx_mock.env.found_docs = docs
    return Reredirects(sphinx_mock).grab_redirects()


def test_absolute_target_from_root_level_source():
    # "a.html" sits in the output root, so the target is relative without "..".
    assert grab({"a": "/x/y/z"}, ["a"]) == {"a": "x/y/z"}


def test_absolute_target_from_nested_source_unchanged():
    assert grab({"a/b": "/x/y/z"}, ["a/b"]) == {"a/b": "../x/y/z"}
    assert grab({"a/b/c": "/x/y/z"}, ["a/b/c"]) == {"a/b/c": "../../x/y/z"}


def test_absolute_target_with_wildcard_uses_matched_docname_depth():
    actual = grab({"a/*": "/x/$source"}, ["a/b", "a/b/c"])
    assert actual == {"a/b": "../x/a/b", "a/b/c": "../../x/a/b/c"}


def test_relative_targets_are_left_alone():
    assert grab({"a": "x/y.html"}, ["a"]) == {"a": "x/y.html"}
    assert grab({"a/*": "../x/$source"}, ["a/b"]) == {"a/b": "../x/a/b"}
