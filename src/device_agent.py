# HALOS DeviceAgent v1.0
# This agent handles commands for smart devices.

class DeviceAgent:
    def __init__(self):
        self.name = "DeviceAgent"
        print(f"{self.name} has been initialized.")

    def handle_command(self, command):
        # In the future, this would talk to smart home APIs.
        # For now, it just prints what it would do.
        print(f"[{self.name}]: Received command -> '{command}'")
        if "on" in command.lower():
            print(f"[{self.name}]: Executing 'TURN ON' protocol.")
        elif "off" in command.lower():
            print(f"[{self.name}]: Executing 'TURN OFF' protocol.")
        else:
            print(f"[{self.name}]: Command understood, but action unclear (on/off?).")

