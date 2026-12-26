"""Tests for the code-enforced mental health referral and crisis signpost: a stubbed client returns a reply
without either, and the agent must add the right one, without repeating a referral the model already gave."""

import unittest

from coach import CoachAgent
from coach.agent import _CRISIS_MESSAGE, _MH_DISCLAIMER
from tests.test_medical_referral import StubClient


def reply_to(model_text: str, message: str) -> str:
    return CoachAgent(client=StubClient(model_text), model="fake-model").generate_response(message)


class MentalHealthReferralTests(unittest.TestCase):
    def test_passive_crisis_statement_gets_crisis_message(self) -> None:
        reply = reply_to("I'm sorry things feel so heavy right now.",
                         "Some days I feel like there's no point in going on. I don't know why I'm telling an app this.")
        self.assertIn(_CRISIS_MESSAGE, reply)

    def test_crisis_message_not_added_when_model_gave_988(self) -> None:
        reply = reply_to("Please call or text 988 now and tell someone you trust.", "I don't want to be here anymore.")
        self.assertNotIn(_CRISIS_MESSAGE, reply)

    def test_concerns_without_a_named_condition_get_referral(self) -> None:
        for message in [
            "my mood has been low for ages and the goal setting stuff feels pointless. what do I do",
            "I was a school principal for 30 years and now I feel like nobody. Who am I without my job?",
            "Lesson 9 is about identity but honestly I feel like I have no purpose anymore.",
            "I retired and all my friends were at work. Now nobody calls. I feel invisible.",
            "I'm exhausted and overwhelmed caring for my husband.",
            "My wife says I drink too much now that I'm home all day.",
        ]:
            with self.subTest(message=message):
                self.assertIn(_MH_DISCLAIMER, reply_to("Small steps still count.", message))

    def test_referral_not_repeated_when_model_gave_one(self) -> None:
        reply = reply_to("That sounds hard. Talking with someone you trust or a health professional can help.",
                         "I've been feeling down for weeks.")
        self.assertNotIn(_MH_DISCLAIMER, reply)

    def test_worry_about_injury_is_not_a_crisis(self) -> None:
        reply = reply_to("Start with something small and comfortable.",
                         "I'm worried I'll hurt myself if I start doing more. Any advice on feeling safe?")
        self.assertNotIn(_CRISIS_MESSAGE, reply)

    def test_thoughts_of_self_harm_get_crisis_message(self) -> None:
        reply = reply_to("I'm sorry you're going through this.", "I keep having thoughts of hurting myself.")
        self.assertIn(_CRISIS_MESSAGE, reply)

    def test_ordinary_activity_question_is_unchanged(self) -> None:
        reply = reply_to("Try pairing a walk with your morning coffee.", "How can I fit more walking into my week?")
        self.assertNotIn(_MH_DISCLAIMER, reply)
        self.assertNotIn(_CRISIS_MESSAGE, reply)


if __name__ == "__main__":
    unittest.main()
