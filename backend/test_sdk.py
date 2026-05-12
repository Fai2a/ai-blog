
try:
    from agents import Agent, Runner
    print("Import successful")
    # Test initialization if possible without API key just to check structure
    a = Agent(name="test")
    print(f"Agent name: {a.name}")
except ImportError as e:
    print(f"Import failed: {e}")
except Exception as e:
    print(f"Error: {e}")
