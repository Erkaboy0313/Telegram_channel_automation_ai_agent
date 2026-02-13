from llm.prompts import SYSTEM_PROMPT_CHAT

class ChatService:
    def __init__(self, llm_client, memory_service):
        self.llm = llm_client
        self.memory = memory_service
        self.max_messages = 10

    async def generate_reply(self, user_id: int, user_text: str) -> str:
        history = await self.memory.get(user_id)

        history.append({"role": "user", "content": user_text})


        
        # Trim history
        if len(history) > self.max_messages:
            history = history[-self.max_messages:]

        # prompt = self._build_prompt(history)
        messages = [
        {"role": "system", "content": SYSTEM_PROMPT_CHAT}
        ] + history
        
        response = await self.llm.chat(
            messages=messages,
            temperature=0.4,
        )

        history.append({"role": "assistant", "content": response})

        await self.memory.save(user_id, history)

        return response

    # def _build_prompt(self, history: list) -> str:
    #     conversation = ""
    #     for msg in history:
    #         role = msg["role"]
    #         content = msg["content"]

    #         if role == "user":
    #             conversation += f"User: {content}\n"
    #         else:
    #             conversation += f"Assistant: {content}\n"

    #     conversation += "Assistant: "
    #     return conversation