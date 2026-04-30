# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators
# @CrewBase
# class WebsiteCrew():
#     """WebsiteCrew crew"""
#     agents: list[BaseAgent]
#     tasks: list[Task]
#     # Learn more about YAML configuration files here:
#     # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
#     # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
#     # If you would like to add tools to your agents, you can learn more about it here:
#     # https://docs.crewai.com/concepts/agents#agent-tools
#     @agent
#     def researcher(self) -> Agent:
#         return Agent(
#             config=self.agents_config['researcher'], # type: ignore[index]
#             verbose=True
#         )
#     @agent
#     def reporting_analyst(self) -> Agent:
#         return Agent(
#             config=self.agents_config['reporting_analyst'], # type: ignore[index]
#             verbose=True
#         )
#     # To learn more about structured task outputs,
#     # task dependencies, and task callbacks, check out the documentation:
#     # https://docs.crewai.com/concepts/tasks#overview-of-a-task
#     @task
#     def research_task(self) -> Task:
#         return Task(
#             config=self.tasks_config['research_task'], # type: ignore[index]
#         )
#     @task
#     def reporting_task(self) -> Task:
#         return Task(
#             config=self.tasks_config['reporting_task'], # type: ignore[index]
#             output_file='report.md'
#         )
#     @crew
#     def crew(self) -> Crew:
#         """Creates the WebsiteCrew crew"""
#         # To learn how to add knowledge sources to your crew, check out the documentation:
#         # https://docs.crewai.com/concepts/knowledge#what-is-knowledge
#         return Crew(
#             agents=self.agents, # Automatically created by the @agent decorator
#             tasks=self.tasks, # Automatically created by the @task decorator
#             process=Process.sequential,
#             verbose=True,
#             # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
#         )
import os

from crewai import LLM, Agent, Crew, Process, Task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import FileWriterTool

# Since you are running locally with an RTX 3060,
# we define the LLMs to point to your Ollama instance.
# You can swap these model names based on what you have pulled.

# General purpose model for architecture and copy
ollama_llm = LLM(model="ollama/qwen3.5:9b", base_url="http://localhost:11434")

# Coding specific model for the frontend tasks
coding_llm = LLM(model="ollama/qwen3.5:9b", base_url="http://localhost:11434")


file_writer_tool = FileWriterTool()


@CrewBase
class WebsiteCrew:
    """Website Generation Crew for local-first development"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def information_architect(self) -> Agent:
        return Agent(
            config=self.agents_config["information_architect"],
            llm=ollama_llm,
            verbose=True,
            tools=[file_writer_tool],
        )

    @agent
    def content_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config["content_specialist"],
            llm=ollama_llm,
            verbose=True,
            tools=[file_writer_tool],
        )

    @agent
    def frontend_developer(self) -> Agent:
        return Agent(
            config=self.agents_config["frontend_developer"],
            llm=coding_llm,  # Using the coding-specialized model
            verbose=True,
            tools=[file_writer_tool],
        )

    # @agent
    # def quality_assurance_analyst(self) -> Agent:
    #     return Agent(
    #         config=self.agents_config["quality_assurance_analyst"],
    #         llm=ollama_llm,
    #         verbose=True,
    #     )

    @task
    def research_and_structure_task(self) -> Task:
        return Task(
            config=self.tasks_config["research_and_structure_task"],
        )

    @task
    def copywriting_task(self) -> Task:
        return Task(
            config=self.tasks_config["copywriting_task"],
        )

    @task
    def frontend_development_task(self) -> Task:
        return Task(
            config=self.tasks_config["frontend_development_task"],
            output_file="output/index.html",  # Saves the final code locally
        )

    # @task
    # def final_quality_review_task(self) -> Task:
    #     return Task(
    #         config=self.tasks_config["final_quality_review_task"],
    #     )

    @crew
    def crew(self) -> Crew:
        """Creates the Website Generation crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
