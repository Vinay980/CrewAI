from crewai import Task
from tools import yt_tool
from agents import blog_researcher, blog_writer


## Research Task

research_task = Task(
    description=(
        "Identify the YouTube video related to the topic {topic}. "
        "Get detailed information and relevant content from the "
        "provided YouTube channel video."
    ),
    expected_output=(
        "A comprehensive three-paragraph report based on the "
        "topic {topic} and the video's content."
    ),
    tools=[yt_tool],
    agent=blog_researcher,
)


## Writing Task

write_task = Task(
    description=(
        "Get the relevant information from the YouTube channel "
        "about the topic {topic}. Use the research findings to "
        "create an informative and engaging blog post."
    ),
    expected_output=(
        "A well-structured blog post summarizing the information "
        "from the YouTube video about {topic}."
    ),
    tools=[yt_tool],
    agent=blog_writer,
    async_execution=False,
    output_file='new-blog-post.md'
)