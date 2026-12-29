<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/top/banner-dark.png" />
  <img src="assets/top/banner-light.png" width="100%" alt="Mallank Gogri. M.S. CS at USC, class of 2028. Fast systems, and AI that knows when to ask a person. Beside the name, a small order book. Along the bottom, a ticker of real numbers: LatencyEngine 42 ns per match, Relay 52 of 55 evals, Trojan Connect top 10 of 90+ teams, TraceLayer top 3 in the financial track, Skill Difference 59 tools, oneTBB PR 2352 and ConcurrentQueue PR 470." />
</picture>

Right now I'm building a small stock exchange in C++ and a quant research platform on top of it, where each part is checked against a published paper or a well-known tool. On the AI side, I build agents where plain code, not the model, decides what's allowed, and I do research on making LLMs more factual across languages.

[LinkedIn](https://linkedin.com/in/mallankgogri) · [Portfolio](https://mallankg.github.io/portfolio/) · [Email](mailto:mallankgogri1@gmail.com)

### Building now

<a href="https://github.com/MallankG/quantbench"><img src="assets/work/quantbench.png" align="left" width="42%" alt="QuantBench backtester page: a step-by-step look at your place in the line of orders at one price." /></a>

**[QuantBench](https://github.com/MallankG/quantbench)**<br />
A quant research platform in C++20. It stores every event of a trading day, backtests strategies and prices options.<br />
[Live site](https://quantbench-one.vercel.app) · [Code](https://github.com/MallankG/quantbench)

<br clear="left" />

<a href="https://github.com/MallankG/LatencyEngine"><img src="assets/work/latencyengine.png" align="left" width="42%" alt="LatencyEngine simulator: a live order book, a price chart and the wire between the exchange and the trader." /></a>

**[LatencyEngine](https://github.com/MallankG/LatencyEngine)**<br />
A small stock exchange and a market-making trader, with lock-free queues and Nasdaq ITCH 5.0 data. 42&nbsp;ns per matching command.<br />
[Live site](https://latencyengine.vercel.app) · [Code](https://github.com/MallankG/LatencyEngine)

<br clear="left" />

<a href="https://github.com/MallankG/healthcare-agent-fleet"><img src="assets/work/relay.png" align="left" width="42%" alt="Relay demo page: a patient message three days after knee surgery, and what Relay does with it." /></a>

**[Relay](https://github.com/MallankG/healthcare-agent-fleet)**<br />
AI agents that book visits, check in after surgery and review bills for a hospital. A person makes every clinical or money call.<br />
[Live site](https://relay-care-demo.vercel.app) · [Code](https://github.com/MallankG/healthcare-agent-fleet)

<br clear="left" />

<a href="https://github.com/MallankG/ScrollXiv"><img src="assets/work/scrollxiv.png" align="left" width="42%" alt="ScrollXiv on phone screens: a short video explaining attention, its sources, and a search for papers." /></a>

**[ScrollXiv](https://github.com/MallankG/ScrollXiv)**<br />
Reels for research: short animated videos that explain arXiv papers, with every sentence linked to its source.<br />
[Live site](https://scrollxiv.vercel.app) · [Code](https://github.com/MallankG/ScrollXiv)

<br clear="left" />

<a href="https://github.com/MallankG/Juno"><img src="assets/work/juno.png" align="left" width="42%" alt="Juno launch screen: Juno remembers. A personal assistant that gets to know you." /></a>

**[Juno](https://github.com/MallankG/Juno)**<br />
A personal assistant that reads your calendar and mail, drafts replies and remembers what you tell it. It never sends mail on its own.<br />
[Live site](https://juno-mallank.vercel.app) · [Demo post](https://x.com/MallankG/status/2136858841988165950) · [Code](https://github.com/MallankG/Juno)

<br clear="left" />

<a href="https://github.com/MallankG/AgentWidget"><img src="assets/work/agentwidget.png" align="left" width="42%" alt="AgentWidget: Claude Code asks to run a command, with Allow once and Deny buttons, above two desktop pets." /></a>

**[AgentWidget](https://github.com/MallankG/AgentWidget)**<br />
A desktop pet for each AI coding agent on your computer. It shows what the agent is doing, and you answer it from the pet.<br />
[Code](https://github.com/MallankG/AgentWidget)

<br clear="left" />

### Also built

- **[Memory Aware](https://github.com/MallankG/memory-aware)**: a local LLM server that shares one model between apps and says why a request waits
- **[Skill Difference](https://github.com/MallankG/skill-difference)**: one local page to manage skills across 59 AI coding tools
- **[Upscore](https://github.com/MallankG/upscore)**: an agent that coaches your credit score up, where every number comes from code, not the model · [Demo video](https://youtu.be/FwU9uwcf6p4)
- **[Wayfare](https://github.com/MallankG/wayfare)**: a group trip planner you chat with on the web, Telegram, Discord or iMessage
- **[Learning How to Ask](https://github.com/MallankG/learning-how-to-ask)**: a reimplementation of the BluePen paper, training a chat model to ask better questions
- **[LLM Techniques](https://github.com/MallankG/LLMtechniques)**: LoRA, DPO, GRPO, KV cache, RoPE and MoE from scratch on a tiny transformer
- **[Earthquake Sentiment Study](https://github.com/MallankG/earthquake-sentiment-analysis)**: 73,582 records on the Nov 2026 Manhattan Beach earthquake, collected from 9 sources and charted

### Hackathons

- **[Trojan Connect](https://github.com/MallankG/TrojanConnect)**: an agent network for USC campus life. Top 10 in AI out of 90+ teams · [Live site](https://trojanconnect.vercel.app) · [Demo video](https://youtu.be/jTQyJYumv5U) · [Devpost](https://devpost.com/software/stilldeciding)
- **[TraceLayer](https://github.com/MallankG/TrojanHacks2026)**: a financial-crime investigation platform, where I built the graph engine. Top 3 in the Financial track at TrojanHacks 2026 · [Live site](https://tracelayer-five.vercel.app) · [Devpost](https://devpost.com/software/tracelayer-matlhk)

### Open source

- **[ConcurrentQueue #470](https://github.com/cameron314/concurrentqueue/pull/470)**: fixes the rollback of failed enqueues with a producer token (open)
- **[oneTBB #2352](https://github.com/uxlfoundation/oneTBB/pull/2352)**: releases resources when creating an arena fails (open)

### Research

- **Knowledge Graph Augmented Multilingual Benchmark for Factual LLM Evaluation** (first author). Accepted at MAI-2026, Springer LNEE
- **FASAL: Crop Recommendation with Google Earth Engine and XAI.** ICERECT 2025 (IEEE)
- **Human Action Recognition** with adaptive graph convolutions and temporal transformers (first author)
- **[Lung Disease Classification](https://github.com/MallankG/Lung-Disease-Classification)** with 16 pretrained CNNs on chest X-rays (co-author)

<details>
<summary><b>Experience, earlier projects and more</b></summary>

<br />

**Experience**

- **Student Worker, USC ITS Learning Environments** · 2026 to present
- **Software Engineer Intern, Quickyearning** · Mumbai · 2025. FastAPI market-data pipelines (150 ms P80 latency), a multi-agent stock prediction system, and a React to Next.js migration
- **Software Engineer Intern, Theta Sound** · Chennai · 2025. Real-time stress detection from earbud signals with TensorFlow Lite
- **B.Tech IT, Honors in DevOps**, DJSCE Mumbai

**Earlier projects**

- **Zirccle** *(private)*: an AI wardrobe and social fashion app with a RAG style assistant. 91 API operations, 237 tests
- **[Puch.AI Inbox Manager](https://github.com/MallankG/puch-inbox-frontend)**: a Gmail subscription manager where LLMs sort senders · [Devpost](https://devpost.com/software/puch)
- **[Unified ETL Platform](https://github.com/MallankG/pipeline)**: ingest, clean, version and export AI-ready datasets · [Live site](https://data-etl-pipeline.vercel.app)
- **Second Brain** *(private)*: an Obsidian knowledge base any AI agent can read and update
- More: [Personal Finance Visualizer](https://github.com/MallankG/Personal-finance-visualizer) ([live](https://personal-finance-visualizer-seven-lemon.vercel.app)) · [Crop Yield Prediction](https://github.com/MallankG/crop-recommendation-system) ([live](https://crop-recommendation-system-research.vercel.app/)) · [Music Recommender](https://github.com/MallankG/Music-Recommender) · [Travel Itinerary](https://github.com/MallankG/Travel-itinerary) · [Portfolio site](https://github.com/MallankG/portfolio)

**Also**

- Runner-up at Techathon (50+ teams) and 6th at TechFiesta (400+ teams). More builds on [Devpost](https://devpost.com/MallankG)
- Research Lead at DJ InIT.ai, Marketing Head at GDG DJSCE, VP of DJSCE MUN

</details>

### Tech stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/top/languages-dark.png" />
  <img src="assets/top/languages-light.png" width="100%" alt="Code by language across 29 public repos: Python 42.3%, TypeScript 30.9%, C++ 10.6%, Rust 8.0%, JavaScript 3.4%, other 4.8%." />
</picture>

**Languages**<br />
<picture><source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?theme=dark&i=cpp,c,python,ts,js,java,rust" /><img src="https://skillicons.dev/icons?theme=light&i=cpp,c,python,ts,js,java,rust" height="40" alt="C++, C, Python, TypeScript, JavaScript, Java and Rust" /></picture>

**Back end and data**<br />
<picture><source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?theme=dark&i=fastapi,flask,nodejs,postgres,mongodb,redis,supabase" /><img src="https://skillicons.dev/icons?theme=light&i=fastapi,flask,nodejs,postgres,mongodb,redis,supabase" height="40" alt="FastAPI, Flask, Node.js, PostgreSQL, MongoDB, Redis and Supabase" /></picture>

**AI and ML**<br />
<picture><source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?theme=dark&i=pytorch,tensorflow" /><img src="https://skillicons.dev/icons?theme=light&i=pytorch,tensorflow" height="40" alt="PyTorch and TensorFlow" /></picture><br />
LangChain · RAG · multi-agent systems · NLP · knowledge graphs

**Front end**<br />
<picture><source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?theme=dark&i=react,nextjs,tailwind" /><img src="https://skillicons.dev/icons?theme=light&i=react,nextjs,tailwind" height="40" alt="React, Next.js and Tailwind CSS" /></picture>

**Build and cloud**<br />
<picture><source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?theme=dark&i=cmake,docker,aws,git,github" /><img src="https://skillicons.dev/icons?theme=light&i=cmake,docker,aws,git,github" height="40" alt="CMake, Docker, AWS, Git and GitHub" /></picture>

### What I'm good at

- **Low-latency C++**: lock-free queues, order books, Nasdaq ITCH 5.0, and timing every step ([LatencyEngine](https://github.com/MallankG/LatencyEngine), [QuantBench](https://github.com/MallankG/quantbench))
- **Quant tools**: storing market data, backtesting and pricing options, each part checked against a paper or a known tool
- **AI agents with guardrails**: plain code decides what an agent may do, a person signs off on the big calls, and evals keep it honest ([Relay](https://github.com/MallankG/healthcare-agent-fleet), [Upscore](https://github.com/MallankG/upscore), [Juno](https://github.com/MallankG/Juno))
- **Training and testing LLMs**: LoRA, DPO and GRPO from scratch, and benchmarks for how factual a model is across languages
- **Full-stack apps**: FastAPI back ends, Next.js front ends, shipped live on Vercel

### GitHub activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-streak-stats.herokuapp.com/?user=mallankg&border_radius=16&card_width=820&background=101318&border=101318&stroke=2C323A&ring=EEF0F2&fire=EEF0F2&currStreakNum=EEF0F2&sideNums=EEF0F2&currStreakLabel=EEF0F2&sideLabels=8C949E&dates=6B7280" />
  <img src="https://github-readme-streak-stats.herokuapp.com/?user=mallankg&border_radius=16&card_width=820&background=F6F4EF&border=F6F4EF&stroke=D6D2C9&ring=15171A&fire=15171A&currStreakNum=15171A&sideNums=15171A&currStreakLabel=15171A&sideLabels=686C74&dates=8A8F98" width="100%" alt="My GitHub contribution streak: total contributions, current streak and longest streak." />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-activity-graph.vercel.app/graph?username=mallankg&area=true&hide_border=true&radius=16&bg_color=101318&color=8C949E&line=EEF0F2&point=EEF0F2&area_color=EEF0F2&title_color=EEF0F2" />
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=mallankg&area=true&hide_border=true&radius=16&bg_color=F6F4EF&color=686C74&line=15171A&point=15171A&area_color=15171A&title_color=15171A" width="100%" alt="A graph of my GitHub contributions per day over the last month." />
</picture>
