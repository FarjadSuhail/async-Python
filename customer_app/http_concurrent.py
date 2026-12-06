import asyncio
import time
import httpx


BASE_URL = "https://jsonplaceholder.typicode.com"


async def fetch_user(client: httpx.AsyncClient):
    # TODO: Fetch /users/1
    # TODO: Check the response status
    # TODO: Return the JSON data
        response = await client.get(
            "https://jsonplaceholder.typicode.com/users/1"
        )
        response.raise_for_status()

        data = response.json()

        print(response.status_code)
        print(data)
        return data
    
async def fetch_posts(client: httpx.AsyncClient):
    # TODO: Fetch /posts?userId=1
    # TODO: Check the response status
    # TODO: Return the JSON data
        response = await client.get(
            f"{BASE_URL}/posts",
            params={"userId": 1}
        )

        response.raise_for_status()
        data = response.json()

        return data


async def main() -> None:
    start = time.perf_counter()

    async with httpx.AsyncClient(timeout=10.0) as client:
        # TODO: Execute both functions concurrently
        # TODO: Print the user's name
        # TODO: Print the number of posts
        
        user, post = await asyncio.gather(
            fetch_user(client),
            fetch_posts(client),
        )

        print(user["name"])
        print("\n")
        print(len(post))

    elapsed = time.perf_counter() - start
    print(f"Execution time: {elapsed:.2f} seconds")


if __name__ == "__main__":
    asyncio.run(main())