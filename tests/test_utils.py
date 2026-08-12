from src.utils import add_item, remove_item


def test_add_item():
    items = []

    result = add_item(items, "Apple")

    assert result is True
    assert items == ["Apple"]


def test_remove_item():
    items = ["Apple", "Banana"]

    result = remove_item(items, "Apple")

    assert result is True
    assert items == ["Banana"]


def test_remove_missing_item():
    items = ["Apple"]

    result = remove_item(items, "Mango")

    assert result is False
    assert items == ["Apple"]


def test_add_empty_item():
    items = []

    result = add_item(items, "   ")

    assert result is False
    assert items == []