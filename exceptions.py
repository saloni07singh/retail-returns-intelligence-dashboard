
class PipelineError(Exception):
    """Base exception for the retail analytics pipeline."""
    pass


class DataValidationError(PipelineError):
    """Raised when uploaded data fails validation."""
    pass


class FileLoadError(PipelineError):
    """Raised when a dataset cannot be loaded."""
    pass
