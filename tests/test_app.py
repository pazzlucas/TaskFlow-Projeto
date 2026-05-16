import pytest
from src.app import TaskFlowAPI

def test_create_task_success():
    api = TaskFlowAPI()
    task = api.create_task("Carregamento Caminhão A", "Alocar 50 caixas")
    assert task["id"] == 1

def test_create_task_no_title():
    api = TaskFlowAPI()
    with pytest.raises(ValueError):
        api.create_task("", "Descrição")

def test_update_status_success():
    api = TaskFlowAPI()
    task = api.create_task("Entrega Rota Sul", "Despachar")
    updated_task = api.update_status(task["id"], "In Progress")
    assert updated_task["status"] == "In Progress"


def test_deadline_retrogrado_error():
    api = TaskFlowAPI()
    with pytest.raises(ValueError, match="A data de prazo final não pode ser retroativa."):
        api.create_task("Tarefa Antiga", "Rota Velha", "2020-01-01")