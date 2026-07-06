"""
==========================================================
AgroCrab AI

Sprint 1

Coordinator Agent Demo

Run

python app.py
==========================================================
"""

from coordinator.coordinator import Coordinator
from shared.logger import logger


def main():

    logger.info("Starting AgroCrab...")

    coordinator = Coordinator()

    print("=" * 60)
    print("🌾 AgroCrab AI")
    print("=" * 60)
    print()

    while True:

        user_message = input(
            "👤 You: "
        ).strip()

        if not user_message:
            continue

        if user_message.lower() in (
            "exit",
            "quit"
        ):
            print("\nGoodbye!")
            break

        try:

            decision = coordinator.plan(
                user_message
            )

            print("\n🤖 Coordinator Decision\n")

            print(
                decision.model_dump_json(
                    indent=4
                )
            )

            print()

        except Exception as exc:

            logger.exception(exc)

            print(
                "\nAn error occurred."
            )


if __name__ == "__main__":
    main()