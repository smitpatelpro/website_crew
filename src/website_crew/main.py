#!/usr/bin/env python
import sys
import warnings
from datetime import datetime

from website_crew.flows.website_flow.website_flow import WebsiteFlow

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# flow locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information


def run():
    """
    Run the flow.
    """
    inputs = {
        "topic": "Software Engineer Portfolio Website",
    }

    try:
        flow = WebsiteFlow()
        flow.kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the flow: {e}")


def run_with_trigger():
    """
    Run the flow with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception(
            "No trigger payload provided. Please provide JSON payload as argument."
        )

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    # Assuming the payload contains the necessary inputs for the flow state
    # We merge the trigger payload with our defaults
    inputs = {
        "topic": trigger_payload.get("topic", "Default Topic"),
    }

    try:
        flow = WebsiteFlow()
        result = flow.kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the flow with trigger: {e}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "trigger":
        run_with_trigger()
    else:
        run()
