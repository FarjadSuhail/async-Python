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


async def main() -> None:
    start = time.perf_counter()

    # customer = await fetch_customer()
    # documents = await fetch_documents()

    customer, documents = await asyncio.gather(
        fetch_customer(),
        fetch_documents()
    )
    
    print(customer)
    print(documents)

    elapsed = time.perf_counter() - start
    print(f"Execution time: {elapsed:.2f} seconds")


if __name__ == "__main__":
    asyncio.run(main())