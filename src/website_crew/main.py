#!/usr/bin/env python
import sys
import warnings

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
    topic = input("Enter the topic for the website: ").strip()
    if not topic:
        raise ValueError("No topic is supplied")

    inputs = {
        "topic": topic,
    }

    flow = WebsiteFlow()
    flow.kickoff(inputs=inputs)


if __name__ == "__main__":
    run()
