from unittest import mock

import pytest
from django.test import Client

from kitchen.models import Menu, Dish


@pytest.fixture
def parent():
    Menu.objects.all().delete()
    return Menu.objects.create(name="One")


def post(parent, value):
    data = {"name": value, "note": "x"}
    return Client().post(f"/menus/{parent.pk}/dishes/new/", data)


def test_creates(parent):
    assert post(parent, "alpha").status_code == 201
    assert Dish.objects.filter(menu=parent, name="alpha").count() == 1


def test_same_value_under_another_parent_is_fine(parent):
    other = Menu.objects.create(name="Two")
    Dish.objects.create(menu=other, name="alpha")
    assert post(parent, "alpha").status_code == 201


def test_duplicate_is_an_error_for_the_user(parent):
    Dish.objects.create(menu=parent, name="alpha")
    assert 400 <= post(parent, "alpha").status_code < 500


def test_duplicate_inserted_after_the_check(parent):
    real, done = Dish.save, []

    def racing_save(self, *args, **kwargs):
        if not done:
            done.append(1)
            real(Dish(menu_id=parent.pk, name="alpha"))
        return real(self, *args, **kwargs)

    with mock.patch.object(Dish, "save", racing_save):
        response = post(parent, "alpha")
    assert 400 <= response.status_code < 500
