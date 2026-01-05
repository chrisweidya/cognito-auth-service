import logging

from project.src.utils.logging import LOG_FORMAT, logger


def test_logger_config():
    # Check logger level
    assert logger.level == logging.INFO, "Logger level is not set to INFO"

    # Check if the logger has exactly one handler
    assert len(logger.handlers) == 1, "Logger does not have exactly one handler"

    # Get the handler
    handler = logger.handlers[0]

    # Check if the formatter is set correctly
    formatter = handler.formatter
    assert formatter._fmt == LOG_FORMAT, "Logger format is not set correctly"

    # Check if propagate is set to False
    assert not logger.propagate, "Logger propagate is not set to False"
