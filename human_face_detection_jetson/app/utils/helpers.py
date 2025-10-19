def log_message(message):
    """Logs a message to the console."""
    print(f"[LOG] {message}")

def measure_performance(start_time, end_time):
    """Calculates and returns the performance in seconds."""
    return end_time - start_time

def validate_model_selection(model_name, available_models):
    """Validates the selected model against available models."""
    if model_name not in available_models:
        raise ValueError(f"Model '{model_name}' is not available. Choose from {available_models}.")