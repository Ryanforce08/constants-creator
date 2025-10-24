# Auto-generated constants from tuner-project.json
# Should not edit manually — regenerate using parse_swerve_json.py

from phoenix6 import (
    CANBus,
    configs,
    swerve,
    units,
)

class SwerveConstants:
    def __init__(self):
        self.steer_closed_loop_output = swerve.ClosedLoopOutputType.VOLTAGE
        self.drive_closed_loop_output = swerve.ClosedLoopOutputType.VOLTAGE

        self.drive_motor_type = swerve.DriveMotorArrangement.TALON_FX_INTEGRATED
        self.steer_motor_type = swerve.SteerMotorArrangement.TALON_FX_INTEGRATED
        self.steer_feedback_type = swerve.SteerFeedbackType.REMOTE_CANCODER

        self.slip_current: units.amperes = 120.0

        self.drive_initial_configs = configs.TalonFXConfiguration()
        self.steer_initial_configs = configs.TalonFXConfiguration().with_current_limits(
            configs.CurrentLimitsConfigs()
            .with_stator_current_limit(120)
            .with_stator_current_limit_enable(True)
        )
        self.encoder_initial_configs = configs.CANcoderConfiguration()
        self.pigeon_configs: configs.Pigeon2Configuration | None = None

        self.canbus = CANBus("can0", "./logs/example.hoot")

        self.speed_at_12_volts: units.meters_per_second = 4.731460295787658

        self.couple_ratio = 3.5714285714285716
        self.drive_gear_ratio = 6.746031746031747
        self.steer_gear_ratio = 21.428571428571427
        self.wheel_radius: units.meters = 0.050800

        self.invert_left_side = False
        self.invert_right_side = True
        self.pigeon_id = 30

        self.steer_inertia: units.kilogram_square_meters = 0.01
        self.drive_inertia: units.kilogram_square_meters = 0.01
        self.steer_friction_voltage: units.volts = 0.0
        self.drive_friction_voltage: units.volts = 0.0

        self.drive_motor_ids = [21, 31, 11, 41]
        self.steer_motor_ids = [22, 32, 12, 42]
        self.encoder_ids = [23, 33, 13, 43]
        self.encoder_offsets: list[float] = [0.15380859375, -0.250244140625, -0.314208984375, -0.33642578125]
