import pytest
from praktikum.database import Database
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


class TestDatabase:
    def setup_method(self):
        self.db = Database()

    def test_available_buns_returns_list_of_buns(self):
        buns = self.db.available_buns()
        assert isinstance(buns, list)
        assert len(buns) == 3
        for bun in buns:
            assert isinstance(bun, Bun)
            assert bun.get_price() > 0

    def test_available_ingredients_returns_list_of_ingredients(self):
        ingredients = self.db.available_ingredients()
        assert isinstance(ingredients, list)
        assert len(ingredients) == 6
        for ingredient in ingredients:
            assert isinstance(ingredient, Ingredient)
            assert ingredient.get_price() > 0