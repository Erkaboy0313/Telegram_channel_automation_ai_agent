from llm.prompts import BASE_SYSTEM_PROMPT,EVALUATION_PROMPT


class Evaluator:
    def __init__(self, client):
        self.client = client

    async def evaluate(self, post: str) -> int:
        prompt = EVALUATION_PROMPT.format(post=post)

        response = await self.client.generate(
            prompt=prompt,
            system=BASE_SYSTEM_PROMPT,
            temperature=0.2,
        )

        try:
            score_line = response.split("Score:")[1].split("\n")[0]
            score = int(score_line.strip())
            return score
        except Exception:
            return 5  # fallback if parsing fails
        
        