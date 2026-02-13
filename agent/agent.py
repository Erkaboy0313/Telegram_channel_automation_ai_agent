class PostAgent:
    def __init__(self, planner, generator, evaluator, topic_manager):
        self.planner = planner
        self.generator = generator
        self.evaluator = evaluator
        self.topic_manager = topic_manager

    async def create_post(self, threshold: int = 7):
        topic = self.topic_manager.get_next_topic()

        if not topic:
            return None

        plan = self.planner.create_plan(topic)

        for attempt in range(3):
            draft = await self.generator.generate(plan)
            score = await self.evaluator.evaluate(draft)

            print(f"Attempt {attempt+1}, Score: {score}")

            if score >= threshold:
                self.topic_manager.mark_as_posted(topic)
                return draft

        self.topic_manager.mark_as_posted(topic)
        return draft