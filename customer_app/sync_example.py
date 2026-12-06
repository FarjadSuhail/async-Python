import time


def fetch_customer() -> str:
    print("Fetching customer...")
    time.sleep(2)
    return "Customer data"


def fetch_documents() -> str:
    print("Fetching documents...")
    time.sleep(3)
    return "Relevant documents"


def main() -> None:
    start = time.perf_counter()

    customer = fetch_customer()
    documents = fetch_documents()

    print(customer)
    print(documents)

    elapsed = time.perf_counter() - start
    print(f"Execution time: {elapsed:.2f} seconds")


if __name__ == "__main__":
    main()