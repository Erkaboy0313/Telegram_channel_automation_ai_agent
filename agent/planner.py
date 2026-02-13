import random
from llm.prompts import (
    TUTORIAL_TEMPLATE,
    # SNIPPET_TEMPLATE,
    TIP_TEMPLATE,
    # DEBUG_TEMPLATE,
)


CONTENT_TYPES = {
    "tutorial": TUTORIAL_TEMPLATE,
    # "snippet": SNIPPET_TEMPLATE,
    "tip": TIP_TEMPLATE,
    # "debug": DEBUG_TEMPLATE,
}


class Planner:
    def create_plan(self, topic: str) -> dict:
        content_type = random.choice(list(CONTENT_TYPES.keys()))
        template = CONTENT_TYPES[content_type]
        return {
            "topic": topic,
            "type": content_type,
            "prompt": template.format(topic=topic),
        }