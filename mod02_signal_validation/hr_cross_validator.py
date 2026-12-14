def validate_hr(ecg_hr: float, ppg_hr: float, spo2_hr: float, params: dict) -> int:
    """
    Validate heart rate (HR) values from ECG, PPG, and SpO2 sensors.

    Args:
        ecg_hr (float): Heart rate from ECG sensor.
        ppg_hr (float): Heart rate from PPG sensor.
        spo2_hr (float): Heart rate from SpO2 sensor.
        params (dict): Dictionary containing validation parameters.

    Returns:
        int: a score representing the error in heart rate measurements
    """
    if 'hr_tolerance' not in params:
        raise ValueError("Missing 'hr_tolerance' in validation parameters.")
    score = 0
    if abs(ecg_hr - ppg_hr) > params['hr_tolerance']:
        score += 1
    if abs(ecg_hr - spo2_hr) > params['hr_tolerance']:
        score += 1
    if abs(ppg_hr - spo2_hr) > params['hr_tolerance']:
        score += 1
    return score