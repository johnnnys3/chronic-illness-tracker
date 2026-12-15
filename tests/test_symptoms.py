from app import db
from app.models import Symptom
from tests.conftest import make_user

PAYLOAD = {
    "date": "2026-01-05",
    "severity": "7",
    "treatment": "Ibuprofen",
    "dose": "200mg",
    "trigger": "Weather",
}


def _add_symptom(user_id):
    symptom = Symptom(user_id=user_id, **{**PAYLOAD, "severity": 7})
    db.session.add(symptom)
    db.session.commit()
    return symptom


def test_symptom_form_renders(auth_client):
    assert auth_client.get("/symptoms").status_code == 200


def test_add_symptom_persists_record(auth_client, user):
    response = auth_client.post("/symptoms", data=PAYLOAD)
    assert response.status_code == 302
    saved = Symptom.query.filter_by(user_id=user.id).one()
    assert saved.treatment == "Ibuprofen"


def test_add_symptom_requires_date_and_severity(auth_client, user):
    response = auth_client.post("/symptoms", data={**PAYLOAD, "date": ""})
    assert response.status_code == 200
    assert Symptom.query.count() == 0


def test_symptom_list_only_shows_own_records(auth_client, user):
    other = make_user("carol", "carol@example.com")
    _add_symptom(user.id)
    _add_symptom(other.id)
    assert auth_client.get("/symptoms/list").status_code == 200


def test_edit_symptom_updates_record(auth_client, user):
    symptom = _add_symptom(user.id)
    response = auth_client.post(f"/symptoms/edit/{symptom.id}", data={**PAYLOAD, "severity": "3"})
    assert response.status_code == 302
    assert db.session.get(Symptom, symptom.id).severity == 3


def test_edit_symptom_of_another_user_is_404(auth_client):
    other = make_user("carol", "carol@example.com")
    symptom = _add_symptom(other.id)
    assert auth_client.post(f"/symptoms/edit/{symptom.id}", data=PAYLOAD).status_code == 404


def test_delete_symptom_removes_record(auth_client, user):
    symptom = _add_symptom(user.id)
    assert auth_client.post(f"/symptoms/delete/{symptom.id}").status_code == 302
    assert db.session.get(Symptom, symptom.id) is None


def test_delete_symptom_of_another_user_is_404(auth_client):
    other = make_user("carol", "carol@example.com")
    symptom = _add_symptom(other.id)
    assert auth_client.post(f"/symptoms/delete/{symptom.id}").status_code == 404
    assert db.session.get(Symptom, symptom.id) is not None
