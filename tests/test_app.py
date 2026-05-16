import pytest
from src.app import TaskFlowAPI

def test_create_task_success():
    api = TaskFlowAPI()
    task = api.create_task("Carregamento Caminhão A", "Alocar 50 caixas de eletrônicos")
    assert task["id"] == 1
    assert task["title"] == "Carregamento Caminhão A"
    assert task["status"] == "To Do"

def test_create_task_no_title():
    api = TaskFlowAPI()
    with pytest.raises(ValueError):
        api.create_task("", "Descrição qualquer")

def test_update_status_success():
    api = TaskFlowAPI()
    task = api.create_task("Entrega Rota Sul", "Despachar motorista")
    updated_task = api.update_status(task["id"], "In Progress")
    assert updated_task["status"] == "In Progress"