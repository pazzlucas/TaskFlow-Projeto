from datetime import datetime

class TaskFlowAPI:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def create_task(self, title, description, deadline_date=None):
        if not title:
            raise ValueError("O título da tarefa não pode ser vazio.")
        
        if deadline_date:
            parsed_date = datetime.strptime(deadline_date, "%Y-%m-%d")
            if parsed_date.date() < datetime.today().date():
                raise ValueError("A data de prazo final não pode ser retroativa.")
        
        task = {
            "id": self.next_id,
            "title": title,
            "description": description,
            "status": "To Do",
            "deadline": deadline_date
        }
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_tasks(self):
        return self.tasks

    def update_status(self, task_id, new_status):
        valid_statuses = ["To Do", "In Progress", "Done"]
        if new_status not in valid_statuses:
            raise ValueError("Status inválido.")
            
        for task in self.tasks:
            if task["id"] == task_id:
                task["status"] = new_status
                return task
        return None