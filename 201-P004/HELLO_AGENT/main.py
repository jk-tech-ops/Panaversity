
import os
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel
from dotenv import load_dotenv

load_dotenv(".env")


# GEMINI_API_KEY = ""

# 1. Which LLM Service?
external_client: AsyncOpenAI = AsyncOpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)


# 2. Which LLM Model?
llm_model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)

agent = Agent(name="Assistant", model=llm_model)
print(agent.name)

result = Runner.run_sync(starting_agent=agent, input="tell me something about yourself ")
print()
print("AGENT RESPONSE: ", result.final_output)


# Code within the code,
# Functions calling themselves,
# Infinite loop's dance.