from hr_assistant.pipeline import build_hr_assistant, ask
from hr_assistant.logger import get_logger

logger = get_logger(__name__)


def main():
    logger.info("===CLI run started")
    print("building the HR policy assistant")
    agent = build_hr_assistant()
    print("assistant ready \n")

    demo_questions = [
        "how many paid annual leaved do i get?",
        "what is the notice period during probation?",
        "can i work from home everyday?"
    ]

    for question in demo_questions:
        print("=" * 60)
        print("QUESTION: ", question)
        print("-" * 60)
        answer = ask(agent, question)
        print("ANSWER: ", answer)
        print("=" * 60)
        print()

    logger.info("=== CLI run finished ===")

if __name__ == "__main__":
    main()

    