import json
from pathlib import Path

def parse_swerve_json(json_path: str, output_path: str = "constants.py"):
    with open(json_path, "r") as f:
        data = json.load(f)

    modules = data["Modules"]
    swerve_opts = data["SwerveOptions"]

    # Extract IDs and offsets from each module (order assumed: FL, FR, BL, BR)
    drive_motor_ids = [m["DriveMotor"]["Id"] for m in modules]
    steer_motor_ids = [m["SteerMotor"]["Id"] for m in modules]
    encoder_ids = [m["Encoder"]["Id"] for m in modules]
    encoder_offsets = [m["EncoderOffset"] for m in modules]

    # Extract SwerveOptions
    speed_at_12v = swerve_opts["kSpeedAt12Volts"]
    drive_ratio = swerve_opts["SwerveModuleConfiguration"]["DriveRatio"]
    steer_ratio = swerve_opts["SwerveModuleConfiguration"]["SteerRatio"]
    couple_ratio = swerve_opts["SwerveModuleConfiguration"]["CouplingRatio"]
    invert_left = swerve_opts["IsLeftSideInverted"]
    invert_right = swerve_opts["IsRightSideInverted"]
    pigeon_id = swerve_opts["Gyro"]["Id"]

    # Convert wheel radius from inches to meters (1 inch = 0.0254 m)
    wheel_radius_m = swerve_opts["WheelRadiusInches"] * 0.0254

    # --- Write constants.py ---
    output = f'''# Auto-generated constants from {Path(json_path).name}
# Do not edit manually — regenerate using parse_swerve_json.py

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

        self.speed_at_12_volts: units.meters_per_second = {speed_at_12v}

        self.couple_ratio = {couple_ratio}
        self.drive_gear_ratio = {drive_ratio}
        self.steer_gear_ratio = {steer_ratio}
        self.wheel_radius: units.meters = {wheel_radius_m:.6f}

        self.invert_left_side = {invert_left}
        self.invert_right_side = {invert_right}
        self.pigeon_id = {pigeon_id}

        self.steer_inertia: units.kilogram_square_meters = 0.01
        self.drive_inertia: units.kilogram_square_meters = 0.01
        self.steer_friction_voltage: units.volts = 0.0
        self.drive_friction_voltage: units.volts = 0.0

        self.drive_motor_ids = {drive_motor_ids}
        self.steer_motor_ids = {steer_motor_ids}
        self.encoder_ids = {encoder_ids}
        self.encoder_offsets: list[float] = {encoder_offsets}
'''

    with open(output_path, "w") as f:
        f.write(output)

    print(f"constants.py generated successfully from {json_path}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Parse swerve config JSON into constants.py")
    parser.add_argument("json_file", default="tuner-constants-project.json", help="Path to swerve JSON file")
    parser.add_argument("-o", "--output", default="constants.py", help="Output constants file path")
    args = parser.parse_args()

    parse_swerve_json(args.json_file, args.output)
