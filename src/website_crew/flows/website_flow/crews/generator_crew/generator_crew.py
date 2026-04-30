from typing import List

from crewai import Agent, Crew, Process, Task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.project import CrewBase, agent, crew, task


@CrewBase
class GeneratorCrew:
    """Generator crew to generate initial website content."""

    agents: List[BaseAgent]
    tasks: List[Task]

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def generator(self) -> Agent:
        return Agent(
            config=self.agents_config["generator"],  # type: ignore[index]
            verbose=True,
        )

    @task
    def generate_website_content(self) -> Task:
        return Task(
            config=self.tasks_config["generate_website_content"],  # type: ignore[index]
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Generator Crew."""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
