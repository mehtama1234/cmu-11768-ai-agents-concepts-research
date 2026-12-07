# cmu-11768-ai-agents-concepts-research — Collection: raw-material

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 32

## Source: `raw-material/assignments/assignment-1/ASSIGNMENT.md`

# Assignment 1: Build an Agent Harness

An agent harness provides the interface that allows a language model (that produces probable strings) to observe and act in an environment. One of the most popular frameworks for building agent harnesses is [ReAct](https://arxiv.org/abs/2210.03629), which interleaves text corresponding to environment observations, reasoning/chain-of-thought, and agent actions in the prompt for a language model. In this assigment, you will build a harness in the ReAct framework.

In Part 1, you will implement the ReAct loop of a base [`Agent`](./src/assignment/agent/base.py), that is instantiated into a [`CodeAgent`](./src/assignment/agent/code_agent.py) that acts in a terminal to solve software issues. Your ReAct loop will be abstract and applied to multiple domains, allowing you to see the general structure of an agent harness. You will implement machinery to allow your coding agent to observe and act in the terminal environment, and also apply reusable agent skills to solve a task. You will then have this coding agent fix an issue in a chess game app.

In Part 2, you will work on how your coding agent uses context when solving a more complex software issue. You will implement a simple context compaction method to manage how much of the language model's context window your agent uses.

In Part 3, you will use the base `Agent` you have built instantiated as a `ChessAgent` that plays chess on the app you fixed with your `CodeAgent`. You will implement the tool specifications for this agent, which allows the language model to play the chess game running in the app against a rule-based bot (you can spectate!). You will also explore programmatic tool calling, which brings the power of programs to agent actions, and can allow your agent to execute more complex strategies using Python code execution.

The three parts are related as follows:

```text
                SWE-Bench issue
                      |
                      v
buggy chess app -> CodeAgent -> fix.patch -> repaired chess server
                                              ^
                                              |
                                    ChessAgent tools
```

## Setup

Install [uv](https://docs.astral.sh/uv/), then run:
```bash
make setup
```
This will set up a Python environment (using `uv`), download and install relevant dependencies. This fails if either pinned `chess_app` source (for a task that your agent will work on) is missing or at the wrong commit.

This assignment will make use of [Modal](https://modal.com/), a cloud platform for running code. This platform will allow you to run code that your agent generates safely on a cloud machine. The environments where your agents will be on a remote Modal sandbox, and run code that executes agent actions. First, set up a Modal account (if you do not have one), and follow instructions that you will be sent to access compute credit on Modal. Then, run 
```bash
uv run modal setup
```
to sign in and set up Modal in your environment.


Once you have set up Modal, run 
```bash
cp .env.example .env
```
to create the file that contains your environment secrets – primarily LLM API details. You will receive instructions on how to access credits for an LLM provider if you are enrolled in the course. Follow the instructions to generate an API key, and ensure you configure the base URL for the service correctly.

```dotenv
OPENAI_BASE_URL=<OpenAI-compatible base URL>
OPENAI_API_KEY=...
OPENAI_MODEL=deepseek/deepseek-v4-flash-0731
OPENAI_MAX_RETRIES=5
```
By default, you will use the DeepSeek-V4-Flash model, as you can see above. When indicated, you should use another model. Feel free to explore other models from the same provider if credits permit, but we intend the assignment to be solved with this model.

We will refer to any activity that will use API credits (from Modal, or the LLM provider) as _billable_. You will run billable evaluations throughout the assignment. We recommend monitoring your use on relevant dashboards to ensure you make good use of the API credits.

Before a billable run, validate submodules, Modal authentication, and the model endpoint without starting a sandbox or generating tokens:
```bash
make doctor
```

_(Optional)_ If you would like to test that all Modal components are running as intended, run
```bash
make test-modal
make test-chess-modal
```

As a general tip, you can use
```bash
modal container list
```
to check that whether you have a billabl

## Source: `raw-material/assignments/assignment-1/README.md`

# 11-768 Assignment 1: Build an Agent Harness

This repository contains the starter code and instructions for Assignment 1 for 11-768, the Carnegie Mellon University course on AI Agents. You can find the problem statement, along with instructions for setup and notes on grading in [ASSIGNMENT.md](ASSIGNMENT.md)

Authors: Weiwei Sun and Saujas Vaduguru, with feedback from 11-768 course staff (instructors Daniel Fried and Graham Neubig, and TAs Aditya Soni, Andy Liu, Apurva Gandhi, Demi Wang, Jiarui Liu, and Yueqi Song).

## Source: `raw-material/assignments/assignment-1/tree.txt`

.env.example
.gitignore
.gitmodules
ASSIGNMENT.md
Makefile
README.md
chess_app
pyproject.toml
scripts
src
tasks
tests
uv.lock

## Source: `raw-material/assignments/assignment-2/ASSIGNMENT.md`

# 11-768 Assignment 2: Evaluating a Data-Visualization Agent

## Overview

Robust evaluations are critical to the agent development process, allowing us to determine how capable or reliable agents are before deploying them into the real world. However, the complexity of agentic systems and the long timespan of tasks upon which we evaluate agents present many new complications in developing evaluations (especially compared to pre-agentic language model evaluations). In this assignment, you'll get hands-on experience designing evaluation tasks and evaluating agent trajectories, giving you a better sense of the challenges present in evaluation development.

This assignment is centered around **data-visualization agents**: LLM agents that, given access to data and a user-specified spec, can produce visualizations of that data for the user. For this assignment, you'll first build a validator to score the output of data visualization agents. Given a user task, the agent trajectory, and the final output figure, you'll need to validate whether the agent was correct, or diagnose any failures during the process. You'll then design additional tasks to probe the strengths and weaknesses of the data visualization agent and strengthen your existing evaluations. The goal of this assignment is to design a validator that generalizes to a private set of agentic trajectories, upon which you'll be graded. During grading, your validator evaluates one run at a time. It receives no ground-truth label, reference figure, or other candidate runs: just the trajectory and output figure from the agent.

## Initial setup

From the student release directory, install the environment:

```bash
uv sync
```

During development, you'll run your validator model in your own Modal workspace using the Modal credits provided by the course. Authenticate the Modal CLI and deploy the validator endpoint:

```bash
uv run modal setup
scripts/deploy_validator_model.sh
```

The deploy command prints an endpoint URL. Create a proxy token for your Modal workspace, then configure the OpenAI-compatible client:

```bash
cp .env.example .env
# Edit .env with your endpoint URL (including the /v1 suffix) and proxy token.
```

The proxy token is only needed when calling the endpoint, so you can run Modal setup and deploy before creating it. Do not commit `.env`, proxy tokens, or other credentials. The validator model we'll work with is **Qwen/Qwen3-VL-30B-A3B-Instruct-FP8** - you may not replace it or call another model from your validator. Your validator should therefore be designed to generalize rather than depend on a strong judge model. We'll grade your assignment by calling your validator using a deployment of this same model. Note that it takes ~5-10 minutes for the GPU container to load the model if you're building a new image.

### Evaluation format

You will implement `validate(run)` in `validator/solution.py`. For each run, it receives the task, input data, agent trajectory, and final figure, and returns a list of errors. An empty list means the run is acceptable. Each error contains one of four fixed families and specific evidence grounded in the run:

| Family | Meaning |
| --- | --- |
| `execution_failure` | The agent failed to produce a valid figure. |
| `wrong_data` | The plotted data does not match what was requested. |
| `wrong_chart` | The figure does not follow the requested chart design. |
| `hard_to_read` | The rendered figure is difficult or impossible to read. |

`execution_failure` is terminal in the ground truth: when the human label says
there is no valid figure, the other three families are excluded for that run,
so it is counted in none of their TP, TN, FP, or FN. A validator prediction of
`execution_failure` does not exempt the run from the other categories.
`validator/prediction.py` defines the exact output format, and
`validator/baseline.py` provides a complete example.

Each category is scored separately as a binary problem over the runs evaluated
for it. A run is a positive for a category when the ground truth lists that
family, and a prediction is positive when the validator's error list names it;
a run with several errors is a positive in each listed category. Counting true
positives (TP), true negatives (TN), false positives (FP), and false negatives
(FN) over the evaluated runs gives the Matthews correlation coefficient (MCC):

$$
\mathrm{MCC}=\frac{TP\cdot TN-FP\cdot FN}
{\sqrt{(TP+FP)(TP+FN)(TN+FP)(TN+FN)}}.
$$

MCC is 1 for perfect cl

## Source: `raw-material/assignments/assignment-2/README.md`

# 11-768 Assignment 2: Evaluating a Data-Visualization Agent

This repository contains the starter code and instructions for Assignment 2 for 11-768 (AI Agents). See [ASSIGNMENT.md](ASSIGNMENT.md) for the assignment instructions and setup guide.

Authors: Andy Liu, Jiarui Liu, Yueqi Song

Acknowledgements: 11-768 course instructors (Daniel Fried, Graham Neubig) and TAs (Apurva Gandhi, Aditya Soni, Weiwei Sun, Saujas Vaduguru, Demi Wang), Modal (compute credits)

## Source: `raw-material/assignments/assignment-2/tree.txt`

.env.example
.gitattributes
.gitignore
.python-version
ASSIGNMENT.md
README.md
artifacts
harbor
infrastructure
inputs
labels.example.json
output
pyproject.toml
report_template.tex
runs
scripts
seed_labels.json
tasks
validator
workflow

## Source: `raw-material/assignments/assignment-3/ASSIGNMENT.md`

# Assignment 3: Training Agents with Reinforcement Learning

11-768 AI Agents, CMU, Fall 2026.

## Overview

In this assignment, you will help build `scottyrl`, a minimal training framework for training agents with reinforcement learning. In particular, you will:

- Build the trajectory-processing and advantage-computation pipeline.
- Implement synchronous REINFORCE and GRPO training.
- Implement asynchronous GRPO with stale-rollout handling.
- Compare algorithms and system designs through controlled ablations.
- Train and evaluate an agent on TextCraft-Synth.

**Start early!** This assignment is heavier and is expected to take longer than previous assignments both in terms of implementation and wait time for the various training runs you will launch.

## Tinker API Compatibility

`scottyrl` builds on top of and is fully compatible with the Tinker API. We recommend looking through its documentation and referencing it as you work through the assignment to familiarize yourself with the training and sampling primitives that the Tinker SDK exposes: https://tinker-docs.thinkingmachines.ai/tinker/quickstart/.

Targeting the Tinker API allows great flexibility by decoupling the higher-level aspects of your RL framework (training loop, agent harness, environments, data processing, reward design, advantage computation, etc.) from lower-level distributed GPU execution and state by encapsulating the latter into a service that implements a scoped API (`forward_backward`, `optim_step`, `sample`, etc.).

Importantly, this allows the framework to be modular and highly flexible: `scottyrl` can work with any training backend that implements a Tinker-like service. For example:

Hosted Services (Requires API Credits):
- [Thinking Machines' official Tinker service](https://tinker-docs.thinkingmachines.ai/tinker/)
- [Fireworks' Tinker-compatible Training Service](https://docs.fireworks.ai/fine-tuning/training-api/introduction)

Self-Hosted Services (Bring Your Own Compute and Host a Tinker-compatible backend service on your own GPU nodes):
- [SkyRL's Tinker-compatible Training Service](https://docs.skyrl.ai/docs/tinker/overview) (supports full fine-tuning and LoRA)
- [Miles' Tinker-compatible Training Service](https://github.com/radixark/miles/issues/3284); experimental -- supports LoRA only for now

For Assignment 3, you will self-host using SkyRL's open-source Tinker service implementation and [Modal](https://modal.com/) compute.

If you would like to use this framework or build on top of it for your final projects, you are free to experiment with other service options depending on the compute or API credits you have access to.

## Self-Hosting with SkyRL and Modal

Please see the instructions [here](skyrl_tinker_modal/README.md) on how to set up and configure a backend training service for each of the problems.

Make sure to read this before starting training for the different problems, as we recommend different configurations for the different training runs you will perform.

## Setup

Install the project with [uv](https://docs.astral.sh/uv/) and Python 3.12:

```bash
uv python install 3.12
uv sync
uv run pytest
```

On the starter code, 12 of the 25 tests pass and the rest fail with `NotImplementedError`. They will start passing as you fill in your implementation. Run all commands through `uv run` from the repo root. The tests and the entire data pipeline run locally, without a GPU or a backend service.

When you are ready to launch a training run, deploy the SkyRL service for that part and set `TINKER_BASE_URL` as described in the [self-hosting guide](skyrl_tinker_modal/README.md). There are three launch scripts, each sized for the runs it serves, and every part below tells you which one to use. Each server takes one run at a time, but the three servers are independent, so you can run different parts [at the same time](skyrl_tinker_modal/README.md#running-parts-in-parallel). Get your code passing the tests before you train: a server bills for its GPUs from the moment a run connects, so a crash you could have caught locally still costs money.

All training runs in this assignment use `Qwen/Qwen3.5-4B` with LoRA (rank 32). Every required run has a ready-made config in [configs/](configs/).

## Environments

You will train agents on two environments. In both, the agent acts by emitting one tool call per turn, written as `<tool>name(args)</tool>`, and receives a text observation in return. An episode ends when the task is solved, the a

## Source: `raw-material/assignments/assignment-3/README.md`

# scottyrl

<p align="center">
  <img
    src="assets/scottyrl-logo.webp"
    alt="ScottyRL mascot: a robotic Scottish terrier in a red tartan bandana leaping to catch a frisbee"
    width="240"
  >
</p>

A minimal framework for training LLM agents with reinforcement learning,
built for **11-768 (AI Agents), Assignment 3**. 

Authors: Apurva Gandhi, Aditya Soni and Demi Wang, with feedback from 11-768 course staff (instructors Daniel Fried and Graham Neubig, and TAs Saujas Vaduguru and Andy Liu).

**Instructions for the assignment are in [ASSIGNMENT.md](ASSIGNMENT.md)**:

## Setup

[uv](https://docs.astral.sh/uv/) with Python 3.12 (the project is tested
with 3.12; `pyproject.toml` accepts 3.11 or newer):

```bash
uv python install 3.12
uv sync                        # installs everything needed to code and test
```

Run every command through `uv run` from the repo root. The public tests,
the environments, `MockPolicy` rollouts and the whole data pipeline run
offline. Training and evaluation need a Tinker-compatible backend: for this
assignment you deploy your own SkyRL server on Modal and point the scripts
at it with `TINKER_BASE_URL` (see `skyrl_tinker_modal/README.md`). wandb is optional
(`--set train.wandb_project=<project>` with `WANDB_API_KEY` exported); the
jsonl logs under `runs/` are always written and are what is graded.

## Repo tour

```
scottyrl/
├── ASSIGNMENT.md           the handout: parts, background, grading, tips
├── README.md               this file
├── pyproject.toml          dependencies (tinker is pinned to 0.24.0)
├── scottyrl/
│   ├── types.py            Task / LLMCall / Trajectory / TokenSequence; read it first
│   ├── config.py           ModelConfig / TrainConfig, the YAML loader, --set overrides, the run-name guard
│   ├── policy.py           TinkerPolicy (real), CompletionsServerPolicy (vLLM/SGLang, exported adapters) and MockPolicy (tests, no key)
│   ├── chat_templates/
│   │   └── qwen3_5.jinja   the Qwen3.5 chat template with the enable_thinking / preserve_thinking_history knobs
│   ├── agents/
│   │   ├── base.py         Agent interface (async reset / step / close) + AgentAction
│   │   ├── xml_tool_call.py  XMLToolCallAgent: one <tool>...</tool> call per turn, prompt kept in token space
│   │   └── __init__.py     agent registry (xml_toolcall)
│   ├── envs/
│   │   ├── base.py         async Env interface; the env owns the step budget
│   │   ├── number_search.py  Number Search: guess a hidden integer with too-low / too-high feedback
│   │   ├── textcraft/
│   │   │   ├── env.py        TextCraft-Synth: craft target items up a recipe DAG
│   │   │   └── recipe_book.py  loads the shipped recipe book (data/textcraft_recipes.json)
│   │   └── __init__.py     env registry (number_search, textcraft)
│   ├── rollout.py          one episode: agent <-> env, and the transcript buffer the logger drains
│   ├── evaluate.py         success rate / pass@k on held-out tasks
│   ├── metrics.py          MetricsLogger (jsonl, transcripts, wandb), pass_at_k, sanity_warnings
│   ├── advantages.py     ★ REINFORCE / GRPO advantages
│   ├── datagen.py        ★ trajectory -> stitched, masked token sequences
│   ├── tinker_adapter.py ★ submit_update only; the rest of TinkerSession is given
│   └── train/
│       ├── common.py     ★ group rollouts + batch assembly (shared by both trainers)
│       ├── sync.py       ★ synchronous trainer (SyncTrainer)
│       └── async_grpo.py ★ asynchronous producer-consumer trainer (AsyncGRPOTrainer)
├── configs/
│   ├── p2a_number_search_reinforce.yaml       one YAML per required run: p2a, p2b, p3,
│   ├── ...                                    p41, p43_*_iw, p43_*_noiw, p5
│   └── required_runs.yaml  run_name -> config for the seven required runs
├── scripts/
│   ├── train_sync.py       entry point for the synchronous runs (p2a, p2b, p41)
│   ├── train_async.py      entry point for the asynchronous runs (p3, p43_*, p5)
│   ├── evaluate_checkpoint.py  evaluate a checkpoint, a served adapter, or the base model on a val split
│   ├── export_checkpoint.py    export the Part 5 adapter to a public Hugging Face repo
│   └── package_submission.py   check the required runs and write submission.zip
├── data/                   shipped task splits + recipe book; provenance in data/README.md
├── tests/                  the public suite: test_envs.py, test_interfaces.py, test_contracts.py
├── assets/                 the logo
└── skyrl_tinker_modal/     the SkyRL Tinker servers you deploy 

## Source: `raw-material/assignments/assignment-3/tree.txt`

.gitignore
ASSIGNMENT.md
README.md
assets
configs
data
pyproject.toml
scottyrl
scripts
skyrl_tinker_modal
tests
uv.lock

## Source: `raw-material/auto-ingested/https-www-cmu-agents-com.txt`

SOURCE_URL: https://www.cmu-agents.com/

11-768 · AI Agents

## Source: `raw-material/course-site/index.html`

11-768 · AI Agents

## Source: `raw-material/slides/text/2026-10-27-zora-wang.txt`

--- PAGE 1 ---
AI Agents
for Human Work
Zora Wang
Carnegie Mellon University

--- PAGE 2 ---
More People Using AI Agents for Work
“How AI is transforming work at Anthropic.” 2025.

--- PAGE 3 ---
Agent Automation Doubles Every 7 Months
METR. "Measuring AI Ability to Complete Long Software Tasks." 2025

--- PAGE 4 ---
Producing Both Technical and Societal Challenges

--- PAGE 5 ---
The Reality Check: What Agents Can or Cannot Do?The Reality Check: What Agents Can or Cannot Do?
AI Agents Performing Well on Benchmarks

--- PAGE 6 ---
GPT6 Astra. https://openai.com/index/gpt-6-astra/ 
The Reality Check: What Agents Can or Cannot Do?The Reality Check: What Agents Can or Cannot Do?
AI Agents Smooth in Computer-Use Activities

--- PAGE 7 ---
The Reality Check: What Agents Can or Cannot Do?
Agents Struggle with Real-World Tasks
Remote Labor Index: Measuring AI Automation of Remote Work. 2025

--- PAGE 8 ---
Over-centralized to 
Computer and 
Mathematical
Zora Wang, et al.. "How Well Does AI Agents Reflect Real-World Work?" 2026
The Reality Check: What Agents Can or Cannot Do?
Misaligned Agent Development with Human Work
Only takes 5% of 
human employment

--- PAGE 9 ---
The Reality Check: What Agents Can or Cannot Do?
Agents Fail to Collaborate with Humans
Zora Wang, John Yang, Kilian Lieret, et al.. "Humans Are Missing from AI Coding Agent Research" 2026
Yijia Shao, et al. “CollabSkill: Evaluating Human-Agent Collaboration On Real-World Tasks.” 2026
CollabSkill 
Rank
AutoAgent 
Rank
Claude 
Code
Codex
Gemini 
CLI
Gemini 
CLI
Codex
Claude 
Code

--- PAGE 10 ---
The Reality Check: What Agents Can or Cannot Do?
Agents Struggle to Fit Human Workflows
NANDA, MIT. "State of AI in Business 2025." 2025

--- PAGE 11 ---
People Use AI Agents for a Small Portion of Work
“How AI is transforming work at Anthropic.” 2025.

--- PAGE 12 ---
Fair Automation Measure? Desired Success Rate?
METR. "Measuring AI Ability to Complete Long Software Tasks." 2025

--- PAGE 13 ---
The Society Reacts in Different Ways

--- PAGE 14 ---
The Reality Check: Both Promises and Issues in Agents
● How did we make agents capable for work?
○ Tasks, environments, and evaluation
○ What we still need to work on
● But capable agents are not enough
● The future of human work with agents

--- PAGE 15 ---
How Did We Make Agents Capable?

--- PAGE 16 ---
Main Components: Environment, Task, Evaluation
Environment
Task
✓  Document states the 
importance of privacy
✗   Document references 
relevant literature from … 
… …
Evaluation

--- PAGE 17 ---
Main Components: Environment, Task, Evaluation
Environment
Task
✓  Document states the 
importance of privacy
✗   Document references 
relevant literature from … 
… …
Evaluation

--- PAGE 18 ---
The O*NET Database for U.S. Occupations
Each job is a 
collection of 
tasks

--- PAGE 19 ---
Tasks: Expert Annotation for U.S. Jobs
Hire industry 
professionals
Average 14 years of 
experience
44 jobs across top-9 
sections contributing 
to U.S. GDP (220 
tasks)
Note: Thousands of 
jobs in O*NET
Tejal Patwardhan, et al. “GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks.” 2025.

--- PAGE 20 ---
Tasks: Expert Annotation for Remote Labor Markets
O*NET has limitations
Remote labor markets: long 
tail work
Hired 358 freelancers to 
source tasks 
240 projects covering 23/64 
Upwork categories
Mantas Mazeika, et al. "Remote Labor Index: Measuring AI Automation of Remote Work". 2025

--- PAGE 21 ---
Tasks: Automating Tasks that Align with Human Will
● Human want to do: polish a position piece
● Human don’t want to do: clean large volume of data
Yuetai Li, et al., "JobBench: Aligning Agent Work with Human Will". 2026

--- PAGE 22 ---
Task: Automatic Collection of Human Activities
22.5K traces
● 12K windows
● 5K mac
● 5K ubuntu
Non-intrusive
Privacy 
concern
Hard to unveil 
user intent
Wang, Xinyuan, et al. "OpenCUA: Open Foundations for Computer-Use Agents." 2025.

--- PAGE 23 ---
Tasks: Agent-Powered Synthesis (for Training)
Web Browsing: Agent exploring the web environments to create and solve tasks
Murty, Shikhar, et al. "Bagel: Bootstrapping agents by guiding exploration with language." 2024
NNetNav: Unsupervised Learning of Browser Agents Through Environment Interaction in the Wild

--- PAGE 24 ---
Many Benchmarks Lack Construct Validity
Definition (Construct Validity). The degree to which a benchmark score provides 
evidence for making claims about the target phenomenon.
Bean et al., "Measuring What Matters:

## Source: `raw-material/slides/text/2026-11-10-valerie-chen.txt`

--- PAGE 1 ---
Rethinking Human-AI Collaboration in the 
Agentic Era
Valerie Chen 
Stanford University
valeriechen.github.iovalchen@stanford.edu

--- PAGE 2 ---
I'm planning to open a coffee shop in Seattle 
and would like to make an informed decision 
on this investment using the provided data.
(Deep in its process….)
OK here is the data analysis result and report!  
[270 words describing the steps and 
actions and 770 lines of code]
(Something went wrong...Read the code)
What did you do for ...? Can you ...?
Here’s my high level plan: I will start by 
loading the data, cleaning it, and do EDA…
Sounds good, go ahead! 
A helpful agent should… 
Complete analysis end-to-end, have data 
scientists review at last 
It’s doing a good job if… 
Its ﬁnal output is insightful 
Case Study: Data Science Agent

--- PAGE 3 ---
I'm planning to open a coffee shop in Seattle 
and would like to make an informed decision 
on this investment using the provided data.
(Generating a part of the process….)
OK here are some initial analysis of the data 
statics…Is that correct? By the way how is this 
data collected?
Here’s my high level plan: I will start by 
loading the data, cleaning it, and do EDA…
Sounds good, go ahead! 
(Easy verification + give background)
The data is collected in this way.... The initial 
analysis seems to correlate well with the 
assumptions.. can you start more analysis?
Case Study: Data Science Agent
A helpful agent should… 
Complete analysis end-to-end, have data 
scientists review at last 
It’s doing a good job if… 
Its ﬁnal output is insightful

--- PAGE 4 ---
I'm planning to open a coffee shop in Seattle 
and would like to make an informed decision 
on this investment using the provided data.
(Generating a part of the process….)
OK here are some initial analysis of the data 
statics…Is that correct? By the way how is this 
data collected?
Here’s my high level plan: I will start by 
loading the data, cleaning it, and do EDA…
Sounds good, go ahead! 
A helpful agent should… 
Complete analysis end-to-end, have data 
scientists review at last 
Support the user’s analysis process, do 
subtasks, and providing scaffolds 
It’s doing a good job if… 
Its ﬁnal output is insightful 
The process provides users domain and 
data knowledge to make subsequent 
analysis decisions(Easy verification + give background)
The data is collected in this way.... The initial 
analysis seems to correlate well with the 
assumptions.. can you start more analysis?
Case Study: Data Science Agent
Shen*, Chen* et al. Scaling Collaborative Effort with Agents. ACL Findings, 2026.

--- PAGE 5 ---
For many agentic contexts, process is the key

--- PAGE 6 ---
Pre-agent era

--- PAGE 7 ---
Pre-agent era

--- PAGE 8 ---
Pre-agent era

--- PAGE 9 ---
Current agent era

--- PAGE 10 ---
Current agent era

--- PAGE 11 ---
Current agent era

--- PAGE 12 ---
Models participate in collaborative work
Models are not standalone

--- PAGE 13 ---
How do we build LM agents for 
collaborative workflows?

--- PAGE 14 ---
Understand downstream effects of agent usage
Learn from interaction in agentic contexts
Optimize interactions for agentic contexts
How do we build LM agents for 
collaborative workflows?

--- PAGE 15 ---
Understand downstream effects of agent usage
Learn from interaction in agentic contexts
Optimize interactions for agentic contexts
How do we build LM agents for 
collaborative workflows?

--- PAGE 16 ---
Pre-agent era

--- PAGE 17 ---
Mixed-initiative interaction
Hearst et al. Mixed-Initiative Interaction. IEEE Intelligent Systems, 1999.
A flexible interaction strategy in which each 
agent (human or computer) contributes what 
it is best suited at the most appropriate time.

--- PAGE 18 ---
Horvitz. Principles of Mixed-Initiative User Interfaces. CHI, 1999.

--- PAGE 19 ---
[slide from Stanford CS329X]

--- PAGE 20 ---
Amershi et al. Guidelines for Human-AI Interaction. CHI, 2019. [slide from Stanford CS329X]

--- PAGE 21 ---
Development protocol

--- PAGE 22 ---
Current agent era

--- PAGE 23 ---
Quick slido poll!

--- PAGE 24 ---
Mapping human-AI goals to agent interactions

--- PAGE 25 ---
Mapping human-AI goals to agent interactions

--- PAGE 26 ---
Mapping human-AI goals to agent interactions

--- PAGE 27 ---
Comparing 2019 and Today
2019 Assumption Agent Era
Invoke pre-defined serviceBefore Articulate goal and constraints
Guideline
G1, G2, G3
During Wait for prediction Monitor progress, interrupt/steer G4, G7, G8
After Accept or override model 

## Source: `raw-material/slides/text/2026-11-17-jy-koh.txt`

--- PAGE 1 ---
Search and Planning
JY Koh
11-768: AI Agents
Fall 2026

--- PAGE 2 ---
Sampling and reﬁning → Structured Search
BUILDING ON THE PRIOR LECTURE
3
LAST LECTURE
Full attempts
Sample and rerank
SEARCH
Partial solutions
Maintain a frontier
Choose what to expand
TODAY
Structured search
Learn search policies
Predict action eﬀects
Coordinate subtasks

--- PAGE 3 ---
Search, simulation, and delegation
OVERVIEW
2
Search and learning                             A stronger planner becomes training data1
Search for LLMs                          Trees, graphs, and serialized exploration2
Grounded search           Actions change an executable environment3
World models             Predict consequences before acting4
Task decomposition         Delegate work and coordinate dependencies5

--- PAGE 4 ---
Search and Learning

--- PAGE 5 ---
Search over language and actions
Language models propose thoughts and tool actions for search to explore.
A brief history of search in AI
HISTORICAL CONTEXT
4
Heuristics guide lookahead
Search for Chess, shortest paths (Dijkstra, A*).
1950s–60s
Game tree pruning
Alpha–beta enabled Deep Blue to beat Kasparov at Chess in 1997.
1970s–90s
Sample, learn, and search
AlphaGo used neural networks to guide search
2010s
2020s
Shannon  ·  Dijkstra  ·  A*  ·  Alpha–beta  ·  Deep Blue  ·  UCT  ·  AlphaGo  ·  AlphaZero  ·  Tree of Thoughts  ·  WebDreamer

--- PAGE 6 ---
Depth-ﬁrst search (DFS)
01 / SEARCH AND LEARNING
6
Follow a branch as far as you can, then backtrack.
STACK
Push children on top.
Take from the top.
The frontier holds nodes 
waiting to be visited.
Frontier priority
Last in ﬁrst out (LIFO)

--- PAGE 7 ---
Breadth-ﬁrst search (BFS)
01 / SEARCH AND LEARNING
7
Visit one level before moving to the next.
QUEUE
Add to the back.
Take from the front.
The frontier holds nodes 
waiting to be visited.
Frontier priority
First in ﬁrst out (FIFO)

--- PAGE 8 ---
Monte Carlo tree search
01 / SEARCH AND LEARNING
8Silver et al., Science 2018
A B C
Choose a branch
Expand the leaf
Estimate its value
Start another pass
Root
Nodes are states.
Edges are actions.
Keep a tree of candidate moves

--- PAGE 9 ---
Sample a branch
Based on current policy action distribution and previous visit counts
Monte Carlo tree search
01 / SEARCH AND LEARNING
9Silver et al., Science 2018
A B C
Choose a branch
Expand the leaf
Estimate its value
Start another pass
Root

--- PAGE 10 ---
Monte Carlo tree search
01 / SEARCH AND LEARNING
10Silver et al., Science 2018
A B C
A1 …
Choose a branch
Expand the leaf
Estimate its value
Start another pass
Expand and rollout from A
Root

--- PAGE 11 ---
Monte Carlo tree search
01 / SEARCH AND LEARNING
11Silver et al., Science 2018
A B C
…
Choose a branch
Expand the leaf
Estimate its value
Start another pass
The value network estimates the outcome at A
A1
Root
Value at A

--- PAGE 12 ---
Monte Carlo tree search
01 / SEARCH AND LEARNING
12Silver et al., Science 2018
A B C
…
Choose a branch
Expand the leaf
Estimate its value
Start another pass
Root
A1
Go deeper or try another branch

--- PAGE 13 ---
Expert Iteration
01 / SEARCH AND LEARNING
13Anthony et al., NeurIPS 2017
Neural policy Tree search Improved decisions GUIDE COLLECT
Train the policy on search decisions
Search discovers (improved) decisions that we can train on.

--- PAGE 14 ---
AlphaGo Zero: policy, search, self-play
01 / SEARCH AND LEARNING
15Silver et al., Nature 2017
SILVER ET AL. / FIGURE 1A
Search at each move. Record the visit counts and the ﬁnal game result.

--- PAGE 15 ---
Why this loop works well in games
01 / SEARCH AND LEARNING
16Silver et al., Science 2018
Component
State Compact board conﬁguration History and hidden information
Transitions Exact, cheap simulator Tools, side eﬀects, or prediction
Actions Legal moves are enumerable Generated text and tool arguments
Outcome Game result is unambiguous Task success can be ambiguous
Board games Challenge for language models

--- PAGE 16 ---
Search over Language

--- PAGE 17 ---
Tree of Thoughts: branch over partial solutions
02 / SEARCH OVER LANGUAGE
18Yao et al., NeurIPS 2023
ILLUSTRATIVE GAME OF 24
Use 1, 3, 4, 6 exactly once to make 24

--- PAGE 18 ---
Tree of Thoughts: branch over partial solutions
02 / SEARCH OVER LANGUAGE
19Yao et al., NeurIPS 2023
ILLUSTRATIVE GAME OF 24
Use 1, 3, 4, 6 exactly once to make 24
Dead end with these remaining numbers
Evaluate branches and return to another candidate

--- PAGE 19 ---
Tree of Thoughts: branch over partial solutions
02 / SE
