import unittest

from chatbot import StoreChatbot


class StoreChatbotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.chatbot = StoreChatbot(
            "data/knowledge_base.json"
        )

    def test_delivery_question(self):
        result = self.chatbot.respond(
            "Quanto tempo demora a entrega?"
        )

        self.assertEqual(
            result["category"],
            "entregas",
        )

        self.assertFalse(
            result["handoff"]
        )

    def test_payment_question(self):
        result = self.chatbot.respond(
            "Posso fazer o pagamento por Pix?"
        )

        self.assertEqual(
            result["category"],
            "pagamentos",
        )

    def test_direct_human_request(self):
        result = self.chatbot.respond(
            "Quero falar com um atendente humano"
        )

        self.assertTrue(
            result["handoff"]
        )

    def test_unknown_question_is_escalated(self):
        result = self.chatbot.respond(
            "Qual é a previsão do tempo em Marte?"
        )

        self.assertEqual(
            result["category"],
            "atendimento_humano",
        )

        self.assertTrue(
            result["handoff"]
        )


if __name__ == "__main__":
    unittest.main()