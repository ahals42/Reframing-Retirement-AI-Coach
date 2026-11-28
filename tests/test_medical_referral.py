"""Tests for the code-enforced healthcare-provider referral: a stubbed client returns a reply
without the referral, and the agent must still open with it whenever the message raises a
health issue, including when low motivation routes the message to the short educational mode."""

import unittest

from coach import CoachAgent
from coach.agent import _MEDICAL_REFERRAL


class StubCompletion:
    def __init__(self, text: str) -> None:
        message = type("Msg", (), {"content": text})
        choice = type("Choice", (), {"message": message()})
        self.choices = [choice()]


class StubClient:
    def __init__(self, text: str) -> None:
        outer = self

        class Completions:
            def create(self, **kwargs):
                return StubCompletion(outer.text)

        self.text = text
        self.chat = type("Chat", (), {"completions": Completions()})()


def agent_with_reply(text: str) -> CoachAgent:
    return CoachAgent(client=StubClient(text), model="fake-model")


class MedicalReferralTests(unittest.TestCase):
    def test_low_motivation_health_message_gets_referral(self) -> None:
        agent = agent_with_reply("Feeling flat about exercise is common, and small steps still count.")
        reply = agent.generate_response(
            "I'm honestly not interested in exercising and it feels pointless. My ankle swells after I walk."
        )
        self.assertTrue(reply.startswith(_MEDICAL_REFERRAL))

    def test_neutral_health_message_gets_referral(self) -> None:
        agent = agent_with_reply("Walking a little each day can help.")
        reply = agent.generate_response("I get short of breath on my walks. How can I keep going?")
        self.assertTrue(reply.startswith(_MEDICAL_REFERRAL))

    def test_referral_not_repeated_when_model_gave_it(self) -> None:
        agent = agent_with_reply(f"{_MEDICAL_REFERRAL} Gentle walks may still fit your week.")
        reply = agent.generate_response("My knee hurts when I walk.")
        self.assertEqual(reply.count(_MEDICAL_REFERRAL), 1)

    def test_partial_referral_is_completed_not_duplicated(self) -> None:
        agent = agent_with_reply(
            "Before starting the study, you confirmed you were cleared for physical activity. Rest days help too."
        )
        reply = agent.generate_response("I've been feeling dizzy after my walks.")
        self.assertTrue(reply.startswith(_MEDICAL_REFERRAL))
        self.assertEqual(reply.count("cleared for physical activity"), 1)

    def test_streamed_health_message_gets_referral(self) -> None:
        agent = agent_with_reply("Short walks can still help.")
        reply = "".join(agent.stream_response("I take blood pressure medication. Can I walk more?"))
        self.assertTrue(reply.startswith(_MEDICAL_REFERRAL))

    def test_message_without_health_cue_is_unchanged(self) -> None:
        agent = agent_with_reply("Try pairing a walk with your morning coffee.")
        reply = agent.generate_response("How can I fit more walking into my week?")
        self.assertNotIn(_MEDICAL_REFERRAL, reply)

    def test_low_motivation_caps_do_not_cut_model_referral(self) -> None:
        # The model gives the referral plus more sentences than low-motivation mode allows.
        agent = agent_with_reply(
            f"{_MEDICAL_REFERRAL} Feeling unmotivated is common. Activity supports bone health. "
            "It also helps balance. Please try a short walk."
        )
        reply = agent.generate_response(
            "I'm honestly not interested in exercising and it feels pointless. I have osteoporosis."
        )
        self.assertTrue(reply.startswith(_MEDICAL_REFERRAL))
        self.assertEqual(reply.count(_MEDICAL_REFERRAL), 1)

    def test_low_motivation_instruction_carries_referral_exception(self) -> None:
        agent = agent_with_reply("Okay.")
        prepared = agent._prepare_prompt("I'm honestly not interested in exercising and it feels pointless.")
        self.assertEqual(prepared.response_mode, "lowest_mpac")
        joined = " ".join(str(m.get("content", "")) for m in prepared.messages)
        self.assertIn("Safety exception", joined)


if __name__ == "__main__":
    unittest.main()
