from time import time

POWER_SUPPLY_PATH = '/sys/class/power_supply/BAT1/'

class BatteryReader:
    """
    Reads battery state from the file system.
    """
    @staticmethod
    def _get_power_supply_parameter(what: str):
        with open(f'{POWER_SUPPLY_PATH}{what}') as f:
            return f.read()

    @staticmethod
    def read_percentage() -> int:
        return int(BatteryReader._get_power_supply_parameter('capacity'))

    @staticmethod
    def read_status() -> str:
        return BatteryReader._get_power_supply_parameter('status')[:-1] # Remove the newline in the end of the file

    @staticmethod
    def read_time() -> int:
        return int(time())
