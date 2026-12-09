class GoogleDrivePresentaionError(Exception):
    pass


class HandlerNotFoundError(GoogleDrivePresentaionError):
    pass


class ScenarioNotFoundError(GoogleDrivePresentaionError):
    pass


class ChoicesEmptyError(GoogleDrivePresentaionError):
    pass


class ChoicesTypeError(GoogleDrivePresentaionError):
    pass

class AdapterTypeError(GoogleDrivePresentaionError):
    pass

class PydanticValidationError(GoogleDrivePresentaionError):
    pass