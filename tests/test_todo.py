from datetime import date, timedelta

import pytest
from pydantic import ValidationError

from main import app
from schemas import TaskUpdate
from utils import calculate_status_message, calculate_urgency, determine_quadrant


TODAY = date(2026, 12, 15)


@pytest.mark.parametrize(
    "offset, important, expected",
    [(3, True, "Q1"), (4, True, "Q2"), (0, False, "Q3"), (None, False, "Q4")],
)
def test_task_quadrant(offset, important, expected):
    deadline = None if offset is None else TODAY + timedelta(days=offset)
    assert determine_quadrant(important, calculate_urgency(deadline, TODAY)) == expected


@pytest.mark.parametrize(
    "deadline, message",
    [
        (None, "Дедлайн не указан"),
        (TODAY - timedelta(days=1), "Задача просрочена"),
        (TODAY, "Дедлайн сегодня"),
        (TODAY + timedelta(days=1), "Все идет по плану!"),
    ],
)
def test_deadline_message(deadline, message):
    assert calculate_status_message(deadline, TODAY) == message


def test_explicit_null_clears_deadline():
    assert TaskUpdate(deadline_at=None).model_dump(exclude_unset=True) == {"deadline_at": None}


@pytest.mark.parametrize("data", [{}, {"title": None}, {"is_important": "false"}])
def test_invalid_update(data):
    with pytest.raises(ValidationError):
        TaskUpdate.model_validate(data)


def test_swagger_authentication():
    schema = app.openapi()
    auth = schema["components"]["securitySchemes"]["OAuth2PasswordBearer"]
    assert auth["flows"]["password"]["tokenUrl"] == "/api/v2/auth/login"
    assert schema["paths"]["/api/v2/tasks"]["get"]["security"]
    assert not schema["paths"]["/api/v2/health"]["get"].get("security")
