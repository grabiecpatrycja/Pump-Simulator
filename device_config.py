START_PRESSURE = 5.8
START_FLOW = 68

PARAMETERS_DELTA_BY_STATE = {
    'STARTING': {
        'temperature': (1.0, 2.0),
        'pressure': (1.5, 2.0),
        'flow': (20.0, 30.0),
        'current': (1.0, 3.0)
    },
    'RUNNING': {
        'temperature': (-1.0, 1.0),
        'pressure': (-0.2, 0.2),
        'flow': (-3.0, 3.0),
        'current': (-0.2, 0.2)
    },
    'ERROR': {
        'temperature': (-0.5, -1.0),
        'pressure': (-2.0, -1.5),
        'flow': (-15.0, -10.0),
        'current': (-6, -5)
    }
}

PARAMETER_LIMITS = {
    'temperature': (25.0, 30.0),
    'pressure': (0.0, 6.2),
    'flow': (0.0, 73.0),
    'current': (0.0, 5.7)
}

ERRORS = {
    'E001_dry_pump': {
        'param': {
            'temperature': (8.0, 12.0),
            'pressure': (-3.0, -2.0),
            'flow': (-35.0, -25.0),
            'current': (-0.5, -0.3)
        },
        'steps': 3
        },
    'E002_low_pressure': {
        'param': {
            'temperature': (1.0, 2.0),
            'pressure': (-3.0, -2.0),
            'flow': (-20.0, -10.0),
            'current': (-0.5, -0.3)
        },
        'steps': 6
        },
    'E003_high_pressure': {
        'param': {
            'temperature': (5.0, 8.0),
            'pressure': (2.0, 3.0),
            'flow': (15.0, 20.0),
            'current': (0.5, 1.0)
        },
        'steps': 4
        },
    'E004_flow_restriction': {
        'param': {
            'temperature': (5.0, 7.0),
            'pressure': (1.5, 2.0),
            'flow': (-25.0, -15.0),
            'current': (0.5, 0.8)
        },
        'steps': 5
        },
    'E005_motor_overload': {
        'param': {
            'temperature': (10.0, 15.0),
            'pressure': (-1.0, 1.0),
            'flow': (-15.0, -10.0),
            'current': (0.7, 1.0)
        },
        'steps': 2
        },
    'E006_voltage_drop': {
        'param': {
            'temperature': (2.0, 4.0),
            'pressure': (1.5, 2.5),
            'flow': (-25.0, -15.0),
            'voltage': (-40.0, -20.0)
        },
        'steps': 4
        },
    'E007_mechanical_jam': {
        'param': {
            'temperature': (15.0, 20.0),
            'pressure': (1.0, 3.0),
            'flow': (-50.0, -40.0),
            'current': (-5.5, -4.5)
        },
        'steps': 1
        },
}