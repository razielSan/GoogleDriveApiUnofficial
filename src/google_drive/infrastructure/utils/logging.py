from typing import List

from pydantic import ValidationError
from pydantic_core import ErrorDetails

def save_validation_errors(error: ValidationError) -> List[ErrorDetails]:
    errors = error.errors(include_input=False)
    return errors
