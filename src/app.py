class TaskFlowAPI:
    def __init__(self):
        # Simula o banco de dados de tarefas em uma lista
        self.tasks = []
        self.next_id = 1

    def create_task(self, title, description):
        if not title:
            raise ValueError("O título da tarefa não pode ser vazio.")
        
        task = {
            "id": self.next_id,
            "title": title,
            "description": description,
            "status": "To Do"  # Toda tarefa logística começa na coluna "A Fazer"
        }
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_tasks(self):
        return self.tasks

    def update_status(self, task_id, new_status):
        valid_statuses = ["To Do", "In Progress", "Done"]
        if new_status not in valid_statuses:
            raise ValueError("Status inválido para o fluxo Scrumban.")
            
        for task in self.tasks:
            if task["id"] == task_id:
                task["status"] = new_status
                return task
        return None