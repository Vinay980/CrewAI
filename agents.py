import os

from dotenv import load_dotenv
from crewai import Agent, LLM
from tools import yt_tool

load_dotenv()

# Retrieve NVIDIA API key
NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY")

if not NVIDIA_API_KEY:
    raise ValueError("NVIDIA_API_KEY is missing from .env file")

# Set NVIDIA NIM environment variable
os.environ["NVIDIA_NIM_API_KEY"] = NVIDIA_API_KEY


# Configure NVIDIA NIM LLM
llm = LLM(
    model="nvidia_nim/nvidia/nemotron-3.5-lightning-30b-a3b",
    api_key=NVIDIA_API_KEY,
    temperature=0.7,
    max_tokens=4096
)


## Create a senior blog content researcher

blog_researcher = Agent(
    role='Blog Researcher from Youtube Videos',
    goal='get the relevant video transcription for the topic {topic} from the provided Yt channel',
    verbose=True,
    memory=False,
    backstory=(
        "Expert in understanding videos in AI Data Science, "
        "Machine Learning and Gen AI and providing suggestions."
    ),
    tools=[yt_tool],
    allow_delegation=True,
    llm=llm
)


## Creating a senior blog writer agent with YT tool

blog_writer = Agent(
    role='Blog Writer',
    goal='Narrate compelling tech stories about the video {topic} from YT video',
    verbose=True,
    memory=False,
    backstory=(
        "With a flair for simplifying complex topics, you craft "
        "engaging narratives that captivate and educate, bringing new "
        "discoveries to light in an accessible manner."
    ),
    tools=[yt_tool],
    allow_delegation=False,
    llm=llm
)