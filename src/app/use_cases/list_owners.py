class ListOwnersUseCase:
    def __init__(self, owner_repository):
        self.owner_repository = owner_repository

    def execute(self):
        return self.owner_repository.get_all()
