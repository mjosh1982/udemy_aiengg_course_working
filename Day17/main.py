import asyncio
from crew import crew, memory_crew


def main():
    result = asyncio.run(crew.kickoff_async())

    print("\n")
    print("=" * 60)
    print("FINAL RESULT")
    print("=" * 60)
    print(result)
    print("\n")
    print("=" * 60)
    print("DEMO 2: CREWAI MEMORY")
    print("=" * 60)

    memory_result = asyncio.run(memory_crew.kickoff_async())

    print("\n")
    print("MEMORY RESULT")
    print("=" * 60)
    print(memory_result)


if __name__ == "__main__":
    main()
