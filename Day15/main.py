from agent.manager import run_manager
from logger import logger
from permissions import demonstrate_permissions


def main():

    print("=" * 50)
    print(" INTELLIGENT MULTI-AGENT SYSTEM")
    print("=" * 50)

    task = input(
        "\nEnter your task: "
    )

    try:

        state = run_manager(
            task
        )

    except ValueError as e:

        logger.error(f"Task failed: {e}")
        print(f"\nError: {e}")

        return

    except RuntimeError as e:

        logger.error(f"LLM unavailable: {e}")
        print(f"\nAgent could not contact the LLM: {e}")

        return

    print("\n" + "=" * 50)
    print(" RESEARCH")
    print("=" * 50)
    print(state["research"])

    print("\n" + "=" * 50)
    print(" CODE")
    print("=" * 50)
    print(state["code"])

    print("\n" + "=" * 50)
    print(" REVIEW")
    print("=" * 50)
    print(state["review"])

    demonstrate_permissions()


if __name__ == "__main__":
    main()
