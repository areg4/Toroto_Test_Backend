class DuplicateInterventionError(Exception):
    def __init__(self, details=None):
        message = "Intervention already exists"
        if details:
            message = f"{message}: {details}"
        super().__init__(message)

class InterventionNotFound(Exception):
    def __init__(self, details=None):
        message = "Intervention not found"
        if details:
            message = f"{message}: {details}"
        super().__init__(message)

class InvalidInterventionData(Exception):
    def __init__(self, details=None):
        message = "Intervention data is invalid"
        if details:
            message = f"{message}: {details}"
        super().__init__(message)

class ForeignKeyInterventionError(Exception):
    def __init__(self, details=None):
        message = "Foreign key constraint error related to the intervention"
        if details:
            message = f"{message}: {details}"
        super().__init__(message)