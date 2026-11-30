
from ai.groq_client import GroqClient
from ai.prompts import REPOSITORY_SUMMARY_PROMPT
from reader.context_builder import build_repository_context


class RepositoryAnalyzer:

    def __init__(self):
        self.client = GroqClient()

    def analyze(self, repo_path):

        context = build_repository_context(repo_path)

        # Split repository context into smaller chunks
        chunk_size = 12000
        chunks = [
            context[i:i + chunk_size]
            for i in range(0, len(context), chunk_size)
        ]

        results = []

        for index, chunk in enumerate(chunks, start=1):

            prompt = REPOSITORY_SUMMARY_PROMPT.format(
                repository_info=chunk
            )

            result = self.client.invoke(prompt)

            results.append(
                f"CHUNK {index} ANALYSIS:\n{result}"
            )

        # Combine individual analyses
        combined_results = "\n\n".join(results)

        return combined_results
