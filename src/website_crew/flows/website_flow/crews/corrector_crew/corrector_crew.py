from typing import List

from crewai import Agent, Crew, Process, Task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.project import CrewBase, agent, crew, task


@CrewBase
class CorrectorCrew:
    """Corrector crew to review and refine website content."""

    agents: List[BaseAgent]
    tasks: List[Task]

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def corrector(self) -> Agent:
        return Agent(
            config=self.agents_config["corrector"],  # type: ignore[index]
            verbose=True,
        )

    @task
    def website_content_correction(self) -> Task:
        return Task(
            config=self.tasks_config["website_content_correction"],  # type: ignore[index]
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Corrector Crew."""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
