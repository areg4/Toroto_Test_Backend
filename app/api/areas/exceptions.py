class DuplicateAreaError(Exception):
    def __init__(self, details=None):
        message = "Area already exists"
        if details:
            message = f"{message}: {details}"
        super().__init__(message)

class AreaNotFound(Exception):
    def __init__(self, details=None):
        message = "Area not found"
        if details:
            message = f"{message}: {details}"
        super().__init__(message)

class InvalidAreaGeometry(Exception):
    def __init__(self, details=None):
        message = "Area geometry is invalid"
        if details:
            message = f"{message}: {details}"
        super().__init__(message)

class ForeignKeyAreaError(Exception):
    def __init__(self, details=None):
        message = "Foreign key constraint error related to the area"
        if details:
            message = f"{message}: {details}"
        super().__init__(message)