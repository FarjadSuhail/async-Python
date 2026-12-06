import asyncio
import time


async def fetch_customer() -> str:
    print("Fetching customer...")
    await asyncio.sleep(2)
    return "Customer data"


async def fetch_documents() -> str:
    print("Fetching documents...")
    await asyncio.sleep(3)
    return "Relevant documents"


async def fetch_account() -> str:
    print("Fetching account...")
    await asyncio.sleep(4)
    return "Account data"


async def main() -> None:
    start = time.perf_counter()

    # TODO: Execute all three functions concurrently
    # TODO: Store and print their results

    customer, documents, accounts = await asyncio.gather(
        fetch_customer(),
        fetch_documents(),
        fetch_account()
    )

    print(customer)
    print(documents)
    print(accounts)


    elapsed = time.perf_counter() - start
    print(f"Execution time: {elapsed:.2f} seconds")


if __name__ == "__main__":
    asyncio.run(main())