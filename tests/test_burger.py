import pytest
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestBurger:
    @pytest.fixture
    def burger(self):
        return Burger()

    @pytest.fixture
    def mock_bun(self):
        bun = Mock(spec=Bun)
        bun.get_name.return_value = "black bun"
        bun.get_price.return_value = 100
        return bun

    @pytest.fixture
    def mock_ingredient_sauce(self):
        ing = Mock(spec=Ingredient)
        ing.get_type.return_value = INGREDIENT_TYPE_SAUCE
        ing.get_name.return_value = "hot sauce"
        ing.get_price.return_value = 100
        return ing

    @pytest.fixture
    def mock_ingredient_filling(self):
        ing = Mock(spec=Ingredient)
        ing.get_type.return_value = INGREDIENT_TYPE_FILLING
        ing.get_name.return_value = "cutlet"
        ing.get_price.return_value = 200
        return ing

    def test_set_buns(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    @pytest.mark.parametrize("count", [1, 3, 5])
    def test_add_ingredient(self, burger, mock_ingredient_sauce, count):
        for _ in range(count):
            burger.add_ingredient(mock_ingredient_sauce)
        assert len(burger.ingredients) == count

    def test_remove_ingredient(self, burger, mock_ingredient_sauce):
        burger.add_ingredient(mock_ingredient_sauce)
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 0

    def test_remove_ingredient_invalid_index(self, burger, mock_ingredient_sauce):
        burger.add_ingredient(mock_ingredient_sauce)
        with pytest.raises(IndexError):
            burger.remove_ingredient(5)

    def test_move_ingredient(self, burger, mock_ingredient_sauce, mock_ingredient_filling):
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)
        burger.move_ingredient(0, 1)
        assert burger.ingredients[0] == mock_ingredient_filling
        assert burger.ingredients[1] == mock_ingredient_sauce

    def test_get_price(self, burger, mock_bun, mock_ingredient_sauce, mock_ingredient_filling):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)
        assert burger.get_price() == 100 * 2 + 100 + 200

    def test_get_price_only_bun(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.get_price() == 100 * 2

    def test_get_receipt(self, burger, mock_bun, mock_ingredient_sauce):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_sauce)
        receipt = burger.get_receipt()
        assert "(==== black bun ====)" in receipt
        assert "= sauce hot sauce =" in receipt
        assert "Price: 300" in receipt