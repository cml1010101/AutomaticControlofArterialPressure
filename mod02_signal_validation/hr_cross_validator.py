def validate_hr(ecg_hr: float, ppg_hr: float, spo2_hr: float, params: dict) -> bool:
    """
    Validate heart rate (HR) values from ECG, PPG, and SpO2 sensors.

    Args:
        ecg_hr (float): Heart rate from ECG sensor.
        ppg_hr (float): Heart rate from PPG sensor.
        spo2_hr (float): Heart rate from SpO2 sensor.
        params (dict): Dictionary containing validation parameters.

    Returns:
        bool: True if the HR values are valid, False otherwise.
    """
    if 'hr_tolerance' not in params:
        raise ValueError("Missing 'hr_tolerance' in validation parameters.")
    if abs(ecg_hr - ppg_hr) > params['hr_tolerance']:
        return False
    if abs(ecg_hr - spo2_hr) > params['hr_tolerance']:
        return False
    if abs(ppg_hr - spo2_hr) > params['hr_tolerance']:
        return False
    return True