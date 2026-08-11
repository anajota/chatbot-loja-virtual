import json
import math
import re
import unicodedata
from collections import Counter
from pathlib import Path


class StoreChatbot:
    """Chatbot de FAQ baseado em similaridade com TF-IDF."""

    STOPWORDS = {
        "a", "ao", "aos", "as", "com", "como", "da", "das",
        "de", "do", "dos", "e", "em", "essa", "esse", "esta",
        "este", "eu", "me", "meu", "minha", "na", "nas", "no",
        "nos", "o", "os", "para", "por", "qual", "que", "se",
        "seu", "sua", "tempo", "um", "uma", "voces",
    }

    def __init__(self, knowledge_base_path: str):
        base_path = Path(__file__).resolve().parent
        path = base_path / knowledge_base_path

        with path.open(encoding="utf-8") as file:
            self.knowledge_base = json.load(file)

        self.questions = []
        self.entries = []

        for entry in self.knowledge_base:
            for question in entry["questions"]:
                self.questions.append(question)
                self.entries.append(entry)

        tokenized = [
            self._tokens(question)
            for question in self.questions
        ]

        document_count = len(tokenized)

        document_frequency = Counter(
            token
            for tokens in tokenized
            for token in set(tokens)
        )

        self.idf = {
            token: math.log(
                (1 + document_count) / (1 + frequency)
            ) + 1
            for token, frequency in document_frequency.items()
        }

        self.question_vectors = [
            self._vector(tokens)
            for tokens in tokenized
        ]

    @staticmethod
    def _normalize(text: str) -> str:
        text = unicodedata.normalize(
            "NFKD",
            text.lower(),
        )

        text = "".join(
            character
            for character in text
            if not unicodedata.combining(character)
        )

        return re.sub(r"[^a-z0-9\s]", " ", text)

    def _tokens(self, text: str) -> list[str]:
        return [
            token
            for token in self._normalize(text).split()
            if len(token) > 1
            and token not in self.STOPWORDS
        ]

    def _vector(
        self,
        tokens: list[str],
    ) -> dict[str, float]:
        frequencies = Counter(tokens)

        return {
            token: (
                1 + math.log(frequency)
            ) * self.idf.get(token, 0.0)
            for token, frequency in frequencies.items()
            if token in self.idf
        }

    @staticmethod
    def _cosine(
        vector_a: dict[str, float],
        vector_b: dict[str, float],
    ) -> float:
        shared = set(vector_a) & set(vector_b)

        numerator = sum(
            vector_a[token] * vector_b[token]
            for token in shared
        )

        norm_a = math.sqrt(
            sum(
                value * value
                for value in vector_a.values()
            )
        )

        norm_b = math.sqrt(
            sum(
                value * value
                for value in vector_b.values()
            )
        )

        if norm_a and norm_b:
            return numerator / (norm_a * norm_b)

        return 0.0

    def respond(self, message: str) -> dict:
        normalized = self._normalize(message)

        human_terms = (
            "atendente",
            "humano",
            "pessoa",
            "suporte",
        )

        if any(
            term in normalized
            for term in human_terms
        ):
            return self._handoff()

        greetings = {
            "oi",
            "ola",
            "bom dia",
            "boa tarde",
            "boa noite",
        }

        if normalized.strip() in greetings:
            return {
                "answer": (
                    "Olá! 👋 Sou a assistente virtual da Loja "
                    "Aurora. Posso ajudar com produtos, pedidos, "
                    "pagamentos, trocas e entregas."
                ),
                "category": "saudacao",
                "confidence": 1.0,
                "handoff": False,
            }

        message_vector = self._vector(
            self._tokens(message)
        )

        similarities = [
            self._cosine(
                message_vector,
                question_vector,
            )
            for question_vector in self.question_vectors
        ]

        best_index = max(
            range(len(similarities)),
            key=similarities.__getitem__,
        )

        confidence = similarities[best_index]

        if confidence < 0.24:
            return self._handoff()

        entry = self.entries[best_index]

        return {
            "answer": entry["answer"],
            "category": entry["category"],
            "confidence": round(confidence, 3),
            "handoff": False,
        }

    @staticmethod
    def _handoff() -> dict:
        return {
            "answer": (
                "Ainda não tenho segurança para responder a "
                "essa pergunta. Vou encaminhar sua solicitação "
                "para uma pessoa da equipe. O atendimento humano "
                "funciona de segunda a sexta, das 9h às 18h."
            ),
            "category": "atendimento_humano",
            "confidence": 0.0,
            "handoff": True,
        }