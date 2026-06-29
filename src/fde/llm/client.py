from openai import OpenAI

from fde.llm.agent import Agent


class OpenAIClient(Agent):
    def __init__(self, model: str = "gpt-4o", temperature: float = 0.2):
        self._client = OpenAI()
        self._model = model
        self._temperature = temperature

    def ask(self, question: str, context: str | None = None) -> str:
        system = (
            "You are an embedded AI assistant. Use exclusively the context "
            "provided below to answer queries. If unknown, state it frankly."
        )
        user = f"Context:\n{context}\n\nQuestion: {question}" if context else question
        response = self._client.chat.completions.create(
            model=self._model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            temperature=self._temperature,
        )
        return response.choices[0].message.content

    def embed(self, text: str, model: str | None = None) -> list[float]:
        resp = self._client.embeddings.create(
            input=[text], model=model or "text-embedding-3-small"
        )
        return resp.data[0].embedding
