# # def add(a: int, b: int) -> int:
# #     return a + b


# # print(add("Hello", "World"))


# from abc import ABC, abstractmethod


# class LLMProvider(ABC):

#     @abstractmethod
#     def generate(self, prompt: str) -> str:
#         pass


# class CustomProvider:

#     def generate(self, prompt: str) -> str:
#         return f"Custom: {prompt}"


# def ask_model(provider: LLMProvider, prompt: str) -> str:
#     return provider.generate(prompt)


# print(ask_model(CustomProvider(), "Hello"))


def get_token_count() -> int:
    raw_tokens = "unknown"
    return int(raw_tokens)


print(get_token_count())