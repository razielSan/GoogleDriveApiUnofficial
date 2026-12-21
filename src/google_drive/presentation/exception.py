from enum import Enum


class GoogleDrivePresentaionError(Exception):
    pass


class HandlerNotFoundError(GoogleDrivePresentaionError):
    pass

class HandlerErrorNotFoundError(GoogleDrivePresentaionError):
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


class PresentationErrorCode(str, Enum):
    P_001 = f"P_001_{HandlerNotFoundError.__name__}"
    P_002 = f"P_002_{ScenarioNotFoundError.__name__}"
    P_003 = f"P_003_{ChoicesEmptyError.__name__}"
    P_004 = f"P_004_{ChoicesTypeError.__name__}"
    P_005 = f"P_005_{AdapterTypeError.__name__}"
    P_006 = f"P_006_{PydanticValidationError.__name__}"
    P_007 = f"P_007_{HandlerErrorNotFoundError.__name__}"

