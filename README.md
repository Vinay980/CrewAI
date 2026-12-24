# CrewAI YouTube Research & Blog Writing Crew

A hands-on **multi-agent AI project** built with [CrewAI](https://www.crewai.com/), Python, NVIDIA NIM, and YouTube transcript tools.

The project uses two collaborating agents to research a topic from **Krish Naik's YouTube channel** and turn relevant video transcripts into a structured technical blog post.

It is designed as a learning project for developers exploring AI agents, task orchestration, custom tools, and LLM-powered workflows.

## What does it do?

Give the crew a topic, for example:

```text
AI vs ML vs DL vs Data Science
```

The workflow then:

1. Looks through a set of recent videos from the configured YouTube channel.
2. Scores video titles against the requested topic using simple word matching.
3. Selects up to three matching videos.
4. Attempts to retrieve English or Hindi transcripts.
5. Passes the research task to a researcher agent.
6. Uses a writer agent to create an informative blog post.
7. Saves the generated article to `new-blog-post.md`.

## Multi-agent workflow

```mermaid
flowchart TD
    A[Topic input] --> B[Crew kickoff]
    B --> C[Blog Researcher Agent]
    C --> D[YouTube Channel Search Tool]
    D --> E[Find matching video titles]
    E --> F[Retrieve available transcripts]
    F --> G[Research summary]
    G --> H[Blog Writer Agent]
    H --> I[Create technical blog post]
    I --> J[Save new-blog-post.md]
```

The crew uses a **sequential process**: the research task runs before the writing task, so the writer can use the research output.

## Agents

| Agent | Responsibility | Tool access |
|---|---|---|
| Blog Researcher | Find relevant videos and gather transcript-based information for the topic. | YouTube Channel Search Tool |
| Blog Writer | Turn the research into a clear, engaging technical blog post. | YouTube Channel Search Tool |

Both agents use the NVIDIA NIM-hosted Nemotron model configured in `agents.py`.

## Custom tool: YouTube Channel Search

The project defines a custom CrewAI tool in `tools.py` using `BaseTool` and a Pydantic input schema.

It currently:

- Searches the videos page for the configured channel: [Krish Naik](https://www.youtube.com/@krishnaik06/videos).
- Inspects up to 50 channel entries.
- Compares topic words with video-title words.
- Selects up to three title matches.
- Tries to fetch transcripts in English or Hindi.
- Returns video titles, links, and transcript text to the agent.

**Important:** this is a lightweight title-word matching approach, not semantic search. Transcript retrieval depends on transcript availability and YouTube's access behavior. A matching video may not have an accessible transcript.

## Tech stack

- **Language:** Python
- **Multi-agent framework:** CrewAI
- **LLM provider:** NVIDIA NIM
- **Model:** `nvidia/nemotron-3.5-lightning-30b-a3b`
- **Custom tool:** CrewAI `BaseTool` + Pydantic
- **YouTube metadata:** yt-dlp
- **Transcripts:** youtube-transcript-api
- **Configuration:** python-dotenv

## Project structure

```text
CrewAI/
├── agents.py          # Researcher and writer agent definitions; NVIDIA NIM setup
├── tasks.py           # Research and blog-writing task definitions
├── tools.py           # Custom YouTube channel search/transcript tool
├── crew.py            # Creates the crew and starts the workflow
├── requirements.txt   # Python package dependencies
├── pyproject.toml     # Project metadata and Python version declaration
├── .env.example       # Environment variable template
├── .gitignore
└── README.md
```

The generated `new-blog-post.md` file is created when the writing task completes and is ignored by Git.

## Getting started

### 1. Prerequisites

- Python version compatible with the installed CrewAI and project dependencies. The current `pyproject.toml` declares `Python >=3.14`; verify package compatibility for your environment before installing.
- An NVIDIA API key with access to the configured NVIDIA NIM model.
- Git and an internet connection.

Get an API key from the [NVIDIA API catalog](https://build.nvidia.com/).

### 2. Clone the repository

```bash
git clone https://github.com/Vinay980/CrewAI.git
cd CrewAI
```

### 3. Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The repository also contains a `pyproject.toml` for project metadata. The current dependency list is maintained in `requirements.txt`.

### 5. Configure environment variables

Copy the example file:

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux**

```bash
cp .env.example .env
```

Add your actual NVIDIA API key to `.env`:

```env
NVIDIA_API_KEY=your_actual_nvidia_api_key
```

The current `agents.py` reads `NVIDIA_API_KEY` and assigns it to `NVIDIA_NIM_API_KEY` for the NVIDIA NIM integration. The example file includes both variable names; the code currently requires `NVIDIA_API_KEY`.

Never commit your real `.env` file or expose API keys in source code, screenshots, or logs. The repository's `.gitignore` excludes `.env`.

## Run the project

From the repository root, with your virtual environment activated and `.env` configured:

```bash
python crew.py
```

The current example runs with the topic configured inside `crew.py`:

```python
result = crew.kickoff(
    inputs={
        "topic": "AI VS ML VS DL vs Data Science"
    }
)
```

The final result is printed in the terminal. The writing task is configured to save its output as:

```text
new-blog-post.md
```

To research a different topic, change the `topic` value in `crew.py` and run the command again.

## Understanding the code

### 1. `tools.py` — custom tool

Defines a typed input schema and a `YoutubeChannelSearchTool` class. Its `_run()` method gathers channel video metadata and attempts transcript retrieval.

### 2. `agents.py` — agent definitions

Configures the NVIDIA NIM LLM and creates the blog researcher and blog writer agents. Each agent has a role, goal, backstory, and tool permissions.

### 3. `tasks.py` — task definitions

Defines the research and writing tasks, their instructions, expected outputs, and assigned agents. The writing task writes its output to `new-blog-post.md`.

### 4. `crew.py` — orchestration

Combines the agents and tasks into a CrewAI crew. The project uses `Process.sequential`, so tasks execute in their defined order.

## Current implementation notes

This repository is a learning implementation. The following are the current boundaries of the code:

- The topic is hardcoded in `crew.py`; there is no CLI, web form, or API input yet.
- Video matching uses overlapping words in the topic and video title. It does not search transcript contents to discover videos.
- The tool checks up to 50 channel entries and returns at most three matching videos.
- Transcript retrieval is attempted in English and Hindi. Videos without accessible transcripts may return an unavailable-transcript message.
- The crew is configured with `memory=False`; persistent agent memory is not enabled.
- The project does not currently include automated tests, a web UI, or an API service.
- The configured model name and NVIDIA API availability depend on the provider's current model catalog and account access.

## Ideas for improvement

If you want to extend this project, here are some useful next steps:

- Replace title word matching with semantic search over video titles and descriptions.
- Add channel selection and configurable search limits.
- Improve transcript error handling and skip unavailable transcripts cleanly.
- Add source links and clear attribution to the generated blog post.
- Add structured output for research findings.
- Add conversation or run history and optional persistent memory.
- Expose topic input through a Streamlit or FastAPI interface.
- Add unit tests for title matching and transcript processing.
- Add retries, rate-limit handling, and structured logging.
- Make model name and channel URL configurable through environment variables.

## Troubleshooting

**NVIDIA API key error**

Check that `.env` is in the project root and that `NVIDIA_API_KEY` contains a valid key. Do not include placeholder text.

**Model or provider error**

Verify that the configured model is available to your NVIDIA API account and that your key has access. Model availability and rate limits can change.

**No relevant videos found**

The current search uses simple word overlap against video titles. Try a topic with words that are likely to appear in the title.

**Transcript unavailable**

Not every video has a transcript accessible through the transcript API. Try another matching video or check the video's transcript availability.

**Package installation errors**

Check your Python version and dependency compatibility. The project currently declares Python `>=3.14` in `pyproject.toml`; adjust that declaration only after choosing and testing a supported environment.

## Learning outcomes

By exploring this project, you can learn how to:

- Design role-based AI agents with CrewAI.
- Define tasks and expected outputs.
- Orchestrate multiple agents using a sequential process.
- Build custom tools with Pydantic schemas.
- Connect an LLM through NVIDIA NIM.
- Retrieve and use external information from YouTube transcripts.
- Generate a useful content artifact through an agent workflow.

## Author

**Vinay Kumar Mahto**

- GitHub: [@Vinay980](https://github.com/Vinay980)
- Portfolio: [vinaykumarmahto.vercel.app](https://vinaykumarmahto.vercel.app)

---

If you're learning CrewAI or building your first multi-agent workflow, feel free to explore the code, experiment with the topic, and build on it. ⭐
