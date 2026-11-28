<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <img src="./assets/hero-light.svg" width="100%" alt="Shivam Kamal, AI/ML Engineer building LLM agents, RAG pipelines and computer vision systems">
</picture>

<p align="center">
  <a href="https://www.linkedin.com/in/shivam-kamal-/"><b>LinkedIn</b></a> &nbsp;·&nbsp;
  <a href="mailto:shivamkamal3379@gmail.com"><b>Email</b></a> &nbsp;·&nbsp;
  <a href="#featured-public-projects"><b>Featured projects</b></a> &nbsp;·&nbsp;
  <a href="#production-and-client-work"><b>Client work</b></a>
</p>

## About Shivam Kamal

**Shivam Kamal is an AI/ML Engineer based in Mohali, India, who builds LLM agents, Retrieval-Augmented Generation (RAG) pipelines and computer vision systems.** I have 2+ years of hands-on experience and work mainly in Python, with LangChain, LangGraph and FastAPI.

I care about what happens after the demo: an agent claiming it saved something it did not, a search system inventing a source, or two users renting the same last item. I handle these in code, with confirmation steps, citation guardrails, locking and tests.

> **Open to AI/ML Engineer, GenAI Engineer and Agentic AI Engineer roles, full-time or contract.** Remote (India or worldwide), or on-site/hybrid in Chandigarh, Mohali and Panchkula. &nbsp;[Get in touch →](mailto:shivamkamal3379@gmail.com)

## What I build

| Area | Problems I solve |
|---|---|
| **LLM agents** | Turn natural-language requests into actions, with intent routing, human confirmation and backend-verified results |
| **RAG and search** | Find answers in large or private data using hybrid retrieval, reranking and citation guardrails |
| **Computer vision** | Detect and read objects such as number plates from live video |
| **AI backends** | Serve AI features through APIs with authentication, data storage, tests and Docker |

## Production and client work

Most client work is under NDA, so client names are withheld and the code is private.

<table>
<tr>
<td width="50%" valign="top">
<h3>Agentic productivity assistant</h3>
<p>Covers 23 intents across tasks, calendar, goals, finances, email drafting and onboarding. A small model detects intent and a larger one executes. Data changes require user confirmation.</p>
<p><sub>LangGraph · Mistral · FastAPI · Redis · LangSmith</sub></p>
</td>
<td width="50%" valign="top">
<h3>Legal research search</h3>
<p>Search over 143,000+ Supreme Court of India judgments. Combines keyword and semantic retrieval with query rewriting, statute mapping and reranking. Ingestion includes OCR fallback and deduplication.</p>
<p><sub>Hybrid search · Reranking · Document pipelines</sub></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3>Privacy-first contact search</h3>
<p>Natural-language search across a personal network, with two-layer retrieval, citation guardrails against invented contacts, voice input and output, and business card OCR.</p>
<p><sub>FastAPI · Qdrant · GPT-4o · Whisper · Docker</sub></p>
</td>
<td width="50%" valign="top">
<h3>Client-intelligence platform</h3>
<p>Reads an agency's client chats and call transcripts, assigns each client a status with a stated reason, and flags neglected accounts and risks. Deployed locally for data privacy.</p>
<p><sub>LLM analysis · Local deployment</sub></p>
</td>
</tr>
</table>

### One pattern I use: never let the agent claim success early

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/guardrail-dark.svg">
  <img src="./assets/guardrail-light.svg" width="100%" alt="Agent flow: user request, intent model, execution model, user confirmation, backend write, verification, then a done or not saved reply">
</picture>

In the productivity assistant, a code-level guardrail stops the model from saying "done" or "saved" until the backend confirms the action.

## Featured public projects

### [Inventory-X](https://github.com/shivamkamal3379/Inventory-X) · Full-stack rental inventory system
For equipment-hire businesses: stock tracking, rental contracts, duration-based billing and customer balances.
- Row-level locking (`SELECT … FOR UPDATE`) to prevent overselling under concurrent requests
- Test suite covering authentication, billing rules, contract lifecycle and stock rules
- CI workflow with PostgreSQL tests, migration drift checks and a Docker stack smoke test

`FastAPI` `SQLAlchemy` `PostgreSQL` `Alembic` `React` `Docker`

### [LangGraph Agentic AI Handbook](https://github.com/shivamkamal3379/agentic-ai-handbook_Langgraph) · Agent patterns in code
Worked examples of sequential, parallel, conditional and iterative workflows, plus persistence, subgraphs, human-in-the-loop, tool calling, MCP, RAG and LangSmith tracing.

`LangGraph` `LangChain` `LangSmith` `MCP` `Streamlit`

### [Automatic Number Plate Recognition](https://github.com/shivamkamal3379/Car-Plate-Detection) · Real-time computer vision
A desktop application that detects vehicles and plates in a camera stream, reads plate text, and sends alerts. Includes image enhancement, burst-frame selection and a watchdog restart.

`Python` `YOLO` `OpenCV` `EasyOCR`

### More to explore
| Project | What it shows |
|---|---|
| [Generative AI Handbook](https://github.com/shivamkamal3379/Generative-Ai-HandBook) | Prompting techniques, RAG, queue-based RAG, a voice agent and Ollama experiments |
| [Antiquity](https://github.com/shivamkamal3379/Prompt-Wars-Antiquity-Platform) | Carbon-footprint web app with a Gemini advisor and component tests, built for PromptWars Virtual |

## Research

**RAFI (Real-Artifact Injection):** independent research on a training method for more robust deep learning in gastrointestinal endoscopy classification. [Preprint on Zenodo](https://zenodo.org/records/21439133).

## Tech stack

| Layer | Tools |
|---|---|
| **LLMs and agents** | LangChain, LangGraph, LangSmith, MCP, OpenAI, Gemini, Mistral |
| **Retrieval** | Qdrant, Pinecone, FAISS, ChromaDB, hybrid search, reranking |
| **ML and vision** | PyTorch, scikit-learn, YOLO, OpenCV, EasyOCR |
| **Backend and data** | Python, FastAPI, Node.js, PostgreSQL, MongoDB, MySQL, Redis |
| **Frontend** | React, Next.js, Tailwind CSS |
| **Delivery** | Docker, GitHub Actions, Git |

## GitHub activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/generated/stats-dark.svg">
  <img src="./assets/generated/stats-light.svg" width="100%" alt="GitHub statistics: contributions, current streak, longest streak and public repositories">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/generated/activity-dark.svg">
  <img src="./assets/generated/activity-light.svg" width="100%" alt="Weekly contribution graph for the last 12 months">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/generated/languages-dark.svg">
  <img src="./assets/generated/languages-light.svg" width="100%" alt="Most-used programming languages in public repositories">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/generated/snake-dark.svg">
  <img src="./assets/generated/snake-light.svg" width="100%" alt="Animated snake moving across the GitHub contribution graph">
</picture>

## Frequently asked questions

### What does Shivam Kamal specialize in?
Shivam Kamal specializes in agentic AI with LangGraph and LangChain, RAG and hybrid search, and computer vision.

### Is Shivam Kamal available for hire?
Yes. He is open to full-time and contract AI engineering roles, remote worldwide or on-site/hybrid in the Chandigarh, Mohali and Panchkula area.

### Where can I see his work?
Public code is linked under [featured public projects](#featured-public-projects). NDA work is summarized under [production and client work](#production-and-client-work).

## Education and mentoring

BCA, Punjabi University, Patiala (2023–2026). I also mentor aspiring AI/ML engineers on Topmate through roadmaps, project reviews and mock interviews.

---

<p align="center">
  <b>Hiring for an AI role, or building with LLM agents?</b><br>
  <a href="mailto:shivamkamal3379@gmail.com">shivamkamal3379@gmail.com</a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/shivam-kamal-/">Connect on LinkedIn</a>
</p>
