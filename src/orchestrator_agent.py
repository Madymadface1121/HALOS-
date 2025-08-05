# HALOS OrchestrationAgent v2.0
# This class defines the main brain of the system.

# --- NEW: Import the DeviceAgent so we can use it ---
from .device_agent import DeviceAgent

class OrchestrationAgent:
    def __init__(self):
        self.name = "HALOS Orchestrator"
        print(f"{self.name} has been initialized.")
        # --- NEW: Create an instance of DeviceAgent when the orchestrator is created ---
        # This is like the orchestrator "hiring" a specialist for device control.
        self.device_agent = DeviceAgent()

    def process_query(self, query):
        print(f"[{self.name}]: Received query -> '{query}'")

        if "weather" in query.lower():
            print("[Orchestrator]: Query requires weather data. Delegating to WeatherAgent (coming soon!).")
        
        # --- MODIFIED: The logic for lights is now upgraded ---
        elif "lights" in query.lower():
            print("[Orchestrator]: Query requires device control. Delegating to DeviceAgent.")
            # --- NEW: Instead of just printing, we now CALL the device agent's method ---
            self.device_agent.handle_command(query)
        else:
            print("[Orchestrator]: Command not yet understood. Awaiting further logic enhancements.")
