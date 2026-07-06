from pathlib import Path

from providers.ollama_provider import OllamaProvider


class ContentAgent:

    def __init__(self):
        self.ai = OllamaProvider()

    def load_prompt(self, filename):
        path = Path("prompts") / filename

        with open(path, "r", encoding="utf-8") as file:
            return file.read()

    def save_output(self, filename, content):
        output_path = Path("outputs") / filename

        with open(output_path, "w", encoding="utf-8") as file:
            file.write(content)

    def research(self, tool_name):

        prompt = self.load_prompt("research.txt")

        prompt = prompt.replace(
            "{{tool_name}}",
            tool_name
        )

        research = self.ai.generate(prompt)

        self.save_output(
            "research.md",
            research
        )

        return research

    def generate_linkedin_post(self, research):

        prompt = self.load_prompt("linkedin_post.txt")

        prompt = prompt.replace(
            "{{research}}",
            research
        )

        post = self.ai.generate(prompt)

        self.save_output(
            "linkedin_post.md",
            post
        )

        return post

    def generate_hashtags(self, research):

        prompt = self.load_prompt("hashtags.txt")

        prompt = prompt.replace(
            "{{research}}",
            research
        )

        hashtags = self.ai.generate(prompt)

        self.save_output(
            "hashtags.txt",
            hashtags
        )

        return hashtags