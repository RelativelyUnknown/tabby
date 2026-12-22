from unittest import mock

import pytest
from django.test import Client

from tracker.models import Organization, Project


@pytest.fixture
def parent():
    Organization.objects.all().delete()
    return Organization.objects.create(name="One")


def post(parent, value):
    data = {"slug": value, "title": "x"}
    return Client().post(f"/orgs/{parent.pk}/projects/new/", data)


def test_creates(parent):
    assert post(parent, "alpha").status_code == 201
    assert Project.objects.filter(organization=parent, slug="alpha").count() == 1


def test_same_value_under_another_parent_is_fine(parent):
    other = Organization.objects.create(name="Two")
    Project.objects.create(organization=other, slug="alpha")
    assert post(parent, "alpha").status_code == 201


def test_duplicate_is_an_error_for_the_user(parent):
    Project.objects.create(organization=parent, slug="alpha")
    assert 400 <= post(parent, "alpha").status_code < 500


def test_duplicate_inserted_after_the_check(parent):
    real, done = Project.save, []

    def racing_save(self, *args, **kwargs):
        if not done:
            done.append(1)
            real(Project(organization_id=parent.pk, slug="alpha"))
        return real(self, *args, **kwargs)

    with mock.patch.object(Project, "save", racing_save):
        response = post(parent, "alpha")
    assert 400 <= response.status_code < 500
