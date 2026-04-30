from crewai.flow.flow import Flow, listen, router, start
from pydantic import BaseModel

from website_crew.flows.website_flow.crews.corrector_crew.corrector_crew import (
    CorrectorCrew,
)
from website_crew.flows.website_flow.crews.generator_crew.generator_crew import (
    GeneratorCrew,
)


class WebsiteState(BaseModel):
    topic: str = ""
    content: str = ""
    iterations: int = 0
    max_iterations: int = 1


class WebsiteFlow(Flow[WebsiteState]):
    @start()
    def generate_content(self):
        print(f"--- Generating initial content for topic: {self.state.topic} ---")
        result = GeneratorCrew().crew().kickoff(inputs={"topic": self.state.topic})
        self.state.content = result.raw
        return self.state.content

    @listen("generate_content")
    def correct_content(self):
        print(f"--- Refining content (Iteration {self.state.iterations + 1}) ---")
        result = (
            CorrectorCrew()
            .crew()
            .kickoff(
                inputs={
                    "topic": self.state.topic,
                    "website_content": self.state.content,
                }
            )
        )
        self.state.content = result.raw
        self.state.iterations += 1
        return self.state.content

    @router("correct_content")
    def check_iterations(self):
        if self.state.iterations < self.state.max_iterations:
            print(
                f"--- More iterations needed: {self.state.iterations}/{self.state.max_iterations} ---"
            )
            return "refine"
        else:
            print("--- Maximum iterations reached. Finalizing website. ---")
            return "finish"

    @listen("refine")
    def loop_back_to_correction(self):
        # This triggers the correction step again
        return self.correct_content()

    @listen("finish")
    def finalize_website(self):
        print("--- Website generation complete! ---")
        print(f"Final content preview: {self.state.content[:100]}...")
        return self.state.content
