import random
from typing import Any, Dict, Optional
from device_config import PARAMETERS_DELTA_BY_STATE, PARAMETER_LIMITS, ERRORS, START_PRESSURE, START_FLOW

class Pump:
    def __init__(self) -> None:
        self.parameters: Dict[str, float] = {
            'temperature': 25.0,
            'pressure': 0.0,
            'flow': 0.0,
            'current': 0.0,
            'voltage': 400.0
        }
        self.state: str = 'OFF'
        self.current_error: Optional[str] = None
        self.error_step_counter: int = 0
        self.reported_error: Optional[str] = None
        self.error_repaired: bool = False
    
    @property
    def _is_off(self) -> bool:
        return self.parameters['pressure'] == 0.0 and self.parameters['flow'] == 0.0 and self.parameters['current'] == 0.0
    
    @property
    def _is_ready(self) -> bool:
        return self.parameters['pressure'] > START_PRESSURE and self.parameters['flow'] > START_FLOW
    
    def _reset_error_state(self) -> None:
        self.state = 'STARTING'
        self.current_error = None
        self.error_step_counter = 0
        self.reported_error = None
        self.error_repaired = False

    def _simulate_on_normal_work(self) -> None:
        parameters = PARAMETERS_DELTA_BY_STATE[self.state]

        for param, (low, high) in parameters.items():
            delta = random.uniform(low, high)
            new_value = self.parameters[param] + delta

            min_val, max_val = PARAMETER_LIMITS.get(param)
            self.parameters[param] = max(min(new_value, max_val), min_val)

    def _simulate_on_error(self) -> None:
        parameters = ERRORS[self.current_error]['param']

        for param, (low, high) in parameters.items():
            delta = random.uniform(low, high)
            self.parameters[param] = max(self.parameters[param] + delta, 0.0)

    def _manage_errors(self) -> None:
        if self.error_repaired:
            self._reset_error_state()
            return

        if self._is_off:
            self.error_repaired = True
            return
        
        self.error_step_counter += 1
        error_steps_limit = ERRORS[self.current_error]['steps']

        if self.error_step_counter > error_steps_limit:
            self.state = 'ERROR'
            self.reported_error = self.current_error
            self._simulate_on_normal_work()
        else:
            self._simulate_on_error()

    def start(self) -> None:
        self.state = 'STARTING'

    def run(self) -> None:
        if self.state == 'STARTING' and self._is_ready:
            self.state = 'RUNNING'

        if self.current_error:
            self._manage_errors()
        elif random.random() < 0.1:
            self.current_error = random.choice(list(ERRORS.keys()))
        else:
            self._simulate_on_normal_work()

    def get_status(self) -> Dict[str, Any]:
        return {
            'temperature': round(self.parameters['temperature'], 2),
            'pressure': round(self.parameters['pressure'], 2),
            'flow': round(self.parameters['flow'], 2),
            'voltage': round(self.parameters['voltage'], 2),
            'current': round(self.parameters['current'], 2),
            'state': self.state,
            'error_code': self.reported_error,
            'error_repaired': self.error_repaired
        }