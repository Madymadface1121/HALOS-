# HALOS Main Startup File
# This file turns the system on.

# From our 'src' folder's 'orchestrator_agent' file, import the 'OrchestrationAgent' class.
from src.orchestrator_agent import OrchestrationAgent

def start_halos():
    # Create an instance of our agent from the class blueprint.
    orchestrator = OrchestrationAgent()
    
    print("--- HALOS is online. Enter your command, or type 'exit' to quit. ---")

    # Loop forever to keep the assistant running
    while True:
        # Ask the user for a command
        user_command = input("> ")

        if user_command.lower() == 'exit':
            print("--- HALOS shutting down. ---")
            break
        
        # Pass the command to the orchestrator to process
        orchestrator.process_query(user_command)

# This is a standard Python line to make the script run when you execute it.
if __name__ == "__main__":
    start_halos()
