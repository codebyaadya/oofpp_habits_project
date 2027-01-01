"""Shared pytest fixtures for the habit tracker tests."""

from datetime import date

import pytest

from habit_tracker.database import HabitDB
from habit_tracker.fixtures import predefined_habits, seed_database

#: Fixed "last day" of the example window, so expected results never change.
REFERENCE = date(2025, 1, 31)


@pytest.fixture
def sample_habits():
    """The 5 predefined habits with 4 weeks of data (not stored in a database)."""
    return predefined_habits(REFERENCE)


@pytest.fixture
def db():
    """An in-memory database pre-loaded with the 5 predefined habits."""
    database = HabitDB(":memory:")
    seed_database(database, REFERENCE)
    yield database
    database.close()
