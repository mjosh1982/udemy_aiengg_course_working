from manager import run_manager


def main():
    print("=" * 50)
    print('INTELLIGENT MULTI-AGENT AI SYSTEM')
    print("=" * 50)

    task = input("\nEnter your task: ")
    state = run_manager(task)
    print("\nResults:")

    print("=" * 50)
    print('Research')
    print("=" * 50)
    print(state['research'])

    print("=" * 50)
    print('Code')
    print("=" * 50)
    print(state['code'])

    print("=" * 50)
    print('Review')
    print("=" * 50)
    print(state['review'])

    print("=" * 50)
    print('HISTORY ')
    print("=" * 50)
    print(state['history'])


if __name__ == "__main__":
    main()
