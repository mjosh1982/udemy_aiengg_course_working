import asyncio
import time

async def research_agent():
    print("Research agent started.")
    await asyncio.sleep(2)  # Simulate research time
    print("Research agent completed.")

async def technology_agent():
    print("Technology agent started.")
    await asyncio.sleep(3)  # Simulate coding time
    print("Technology agent completed.")

async def review_agent():
    print("Review agent started.")
    await asyncio.sleep(1)  # Simulate review time
    print("Review agent completed.")


async def run_sequential():
    print("Running agents sequentially...")
    await research_agent()
    await technology_agent()
    await review_agent()
    print("All agents completed sequentially.")


async def run_parallel():
    print("Running agents in parallel...")
    await asyncio.gather(
        research_agent(),
        technology_agent(),
        review_agent()
    )
    print("All agents completed in parallel.")

def main():
    start_time = time.time()
    asyncio.run(run_sequential())
    sequential_duration = time.time() - start_time
    print(f"Sequential execution took {sequential_duration:.2f} seconds.\n")

    start_time = time.time()
    asyncio.run(run_parallel())
    parallel_duration = time.time() - start_time
    print(f"Parallel execution took {parallel_duration:.2f} seconds.")

if __name__ == "__main__":
    main()
