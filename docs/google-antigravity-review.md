---
title: "Google Antigravity Review: A Daily User’s Verdict on the Agent-First IDE, 2.0 and the CLI"
slug: "google-antigravity-review"
date: "2026-12-09T09:18:27"
author: "Avi Perera"
canonical_url: "https://aviperera.com/google-antigravity-review/"
source: "https://aviperera.com"
---

<link rel="canonical" href="https://aviperera.com/google-antigravity-review/" />

# Google Antigravity Review: A Daily User’s Verdict on the Agent-First IDE, 2.0 and the CLI

> [!NOTE]
> **Canonical Source**: This dossier was authored by [Avi Perera](https://aviperera.com) and originally published at **[https://aviperera.com/google-antigravity-review/](https://aviperera.com/google-antigravity-review/)**.
> Published on `2026-12-09`.

---

**

Disclosure and independence.** This review is unsponsored. I have no affiliate link, sponsorship, free subscription or other commercial arrangement with Google, and I paid for the access I describe. My full review policy is at the end of this post.**Last updated: December 5, 2026.** Updated for the post–2 November tier changes (removal of Claude 4.6 and GPT-OSS-120b from lower tiers), the rollout of the Gemini 4 lineup (**Carbon**, **Neon**, and **Argon**), and current surface availability across the classic IDE, 2.0 app, and CLI.

**Google Antigravity** is a tool I open every day, from the first day it was launched, and as of 2 November 2026, it is also a product in the middle of an identity crisis. I use it as my main orchestration platform for multi-agent AI systems and processes, and for everyday development work. I spend most of my time in the **classic Antigravity IDE**—I still prefer its VS Code-fork layout over the standalone 2.0 Agent Manager—paired with **CLI workflows** on the Google AI Pro ($20/mo) tier. I use it to build and maintain production web applications like the **[Sovereign Intelligence Dashboard](https://app.sovdash.com)** (app.sovdash.com) and its [simulation engine](https://sim.sovdash.com) (sim.sovdash.com), open-source legal-tech infrastructure such as **[Lex Machina](https://a-vip.github.io/lex-machina/)** (an AI, cyber, and international law Git corpus and MCP server), and automated research pipelines. That daily use is why I can tell you what it does well. It is also why I am blunt about what Google keeps getting wrong.**

My one-line verdict:** Antigravity is one of the best workspaces I have used for running several AI agents in parallel and checking what they did, held back by a shifting product line, a quota Google refuses to put numbers on, and terms that punish you for stepping outside Google’s own tools. This review covers what it is today, how I use it for orchestration, what I like, what I dislike, what it costs, whether it is safe for serious work, and how it compares with Cursor and Claude Code. I read it as a governance researcher as well as a developer, so expect questions about autonomy, accountability and data.**

## Key takeaways

- What it is now:** “Antigravity” is four products under one name: the 2.0 desktop app, the Antigravity CLI, an SDK and the original IDE. Google calls 2.0 the future and says the IDE will lose its Agent Manager in a coming release.

- **Strongest feature:** Artifacts (plans, task lists, screenshots and browser recordings) make agent work inspectable, which matters more than raw model quality once you run several agents at once.

- **Biggest weakness:** quota. Google describes limits in words rather than numbers, changed them repeatedly in 2026, and paid users reported multi-day lockouts.

- **Biggest risk:** Google’s terms treat access through third-party tools as a breach that can suspend your Antigravity account, and it has suspended paying users before.

- **Models:** Antigravity’s lineup now spans the Gemini 4 family (**Carbon**, **Neon**, and **Argon**) alongside **Gemini 3.8 Flash**, plus **Claude Sonnet 5.5** and **Opus 5.5** on paid Google plans. Lower tiers lost **Claude 4.6** and **GPT-OSS-120b** on 2 November, and surface parity remains uneven—not every Gemini 4 variant is exposed identically across the classic IDE, 2.0 app, and CLI.

- **Who should use it:** developers who want cheap, fast parallel agents or already pay for Google AI Pro. Keep a second tool installed for the weeks the quota runs out.

## Scorecard

CriterionWeightDraft score (out of 10)WhyMulti-agent orchestration25%8.5Parallel agents, Artifacts, scheduling, and granular approval gates are genuinely best-in-classModel quality and choice20%8Strong Gemini 4 lineup (Carbon, Neon, Argon) + Gemini 3.8 Flash + Claude 5.5 on paid tiers; docked for surface fragmentation and no OpenAI frontier modelsReliability and stability20%5Forced 2.0 transition, auto-update misfire, and impending Agent Manager removal from the classic IDECost and quota transparency15%3Still no published token/prompt numbers, recurring limit changes, and unpredictable lockout windowsSecurity and data governance10%6Opt-out and Cloud enterprise routes exist, but consumer defaults and third-party suspension terms demand strict operational hygieneInteroperability10%6Editor extensions and headless CLI help, but closed-source CLI transition, no ACP support, and no migration path for legacy Gemini CLI MCP setups hurt**Weighted total**100%**6.4 / 10**Roughly 3 out of 5 stars

## What is Google Antigravity in November 2026?

Google Antigravity is Google’s agent-first development platform, and since May 2026 it is a family of four products rather than one IDE. It launched on 18 November 2025 alongside Gemini 3 as a VS Code-style editor with a separate Agent Manager, built by the team Google hired from Windsurf ([The Pragmatic Engineer](https://blog.pragmaticengineer.com/the-pulse-antigravity-2-0-takes-ide-out-of-its-new-ide/) reports a deal worth $2.4 billion). On 19 May 2026, at Google I/O, Google launched [Antigravity 2.0](https://antigravity.google/blog/introducing-google-antigravity-2-0), a standalone desktop app in which, in Google’s words, there is no IDE.

SurfaceWhat it isWorth knowingAntigravity 2.0 appStandalone agent-first desktop app for macOS, Windows and LinuxGoogle’s stated future. Runs subagents, background tasks and scheduled tasksAntigravity CLITerminal agent that replaces the open-source Gemini CLIClosed source, with a headless mode for scriptingAntigravity SDKPython SDK for building on the same agent harnessDescribed as a research preview at launchAntigravity IDEThe original VS Code-based editorGoogle says it will remove the Agent Manager from the IDE in a later releaseIDE extensionsAdded 20 August 2026 for VS Code, Visual Studio, JetBrains, Zed and XcodeLets you use Antigravity agents without Google’s editor

DateWhat happened18 Nov 2025Launch with Gemini 3 as a free public previewFeb 2026[The Register](https://www.theregister.com/software/2026/02/23/google-antigravity-falls-to-earth-under-compute-burden/4676154) reports Google suspending Antigravity access for users routing through third-party tools, including paying subscribersMar 2026Credits and weekly waits trigger [user protests](https://www.theregister.com/software/2026/03/12/users-protest-as-google-antigravity-price-floats-upward/5227776)19 May 2026Antigravity 2.0 launches and Google rewrites its plansWeek of 19 MayGoogle [triples Gemini limits twice](https://9to5google.com/2026/05/21/google-has-tripled-gemini-usage-limits-for-antigravity-twice/) after users say the new quota ran dryJun 2026Paid users report multi-day lockouts on [Google’s developer forum](https://discuss.ai.google.dev/t/bug-antigravity-weekly-quota-system-completely-broken-4-day-lockouts-hitting-multiple-accounts-instantly/169969)Oct 2026Claude Sonnet 5.5 and Opus 5.5 added to Google’s [model list](https://antigravity.google/docs/models) for paid plans; Gemini 4 Carbon tops the Coding Agent Index running on the Antigravity CLI harness2 Nov 2026Claude 4.6 and GPT-OSS-120b removed from Free and Google AI Plus tiersNov–Dec 2026Gemini 4 lineup expands across Google’s ecosystem with **Carbon**, **Neon**, and **Argon**, deepening the split between what ships in the 2.0 app/CLI versus the legacy IDE

The naming is a genuine problem. The Pragmatic Engineer found that updating the IDE silently installed the 2.0 app, leaving a test machine with two applications and neither of them an IDE, and judged the rollout rushed. Google’s own launch post concedes that the Agent Manager inside the IDE is not particularly intuitive. For someone who runs orchestration inside the IDE, that roadmap points away from where I work.

## How do I use Antigravity for multi-agent orchestration?

I use Antigravity as the control room for several AI agents working at once. Orchestration, for readers new to the term, means one place that starts agents, gives each a task, watches what they produce and lets a human approve or stop them. A planner agent breaks a job into pieces, worker agents do the pieces in parallel, and you review the results. Antigravity’s Agent Manager surface exists for exactly this, and 2.0 adds subagents that the main agent spawns itself, tasks that run in the background, and scheduled tasks.**

In practice, my workflow splits cleanly between architecture and parallel execution. On a build like [SovDash](https://sovdash.com)** or **[Lex Machina](https://a-vip.github.io/lex-machina/)**, I rarely run a single monolithic prompt; I typically run **three to five scoped agents in parallel**—for example, one refactoring frontend state or dashboard components, a second writing ingestion scripts or schema parsers for international treaty diffs, and a third drafting tests or auditing API routes against Cloudflare/Vercel deployment constraints.

On a good day, that compresses **a full afternoon** of boilerplate and cross-file plumbing** into forty minutes** of focused review, while I stay in the editor verifying edge cases and domain logic. On a bad day, two parallel agents drift into conflicting assumptions across shared files, or an opaque five-hour quota wall interrupts a run mid-refactor—forcing me to fall back to terminal workflows and manually reconcile half-finished branches.**

The thing that makes this workable is review. When one agent edits one file, you can read the diff. When five agents edit twenty files, you need a record of intent and evidence, and Antigravity’s design assumes that. I treat the autonomy settings the way I treat human oversight in my international AI policy work: the question is always where the human decision sits, and whether the system lets you move it.

## What do I like about Antigravity?

The five things I rate most are Artifacts, adjustable autonomy, parallel agents, a built-in browser agent and flexible model choice. These are drawn from documented features and from my own use, and I flag where you should verify against your setup.

1. Artifacts make agent work auditable.** Antigravity saves plans, task lists, screenshots and browser recordings as it works, so you review evidence rather than a wall of chat. [The New Stack’s hands-on review](https://thenewstack.io/hands-on-with-antigravity-googles-newest-ai-coding-experiment/) praised its contextual understanding, and in my experience, the evidence trail is what separates a toy from a tool you can trust with a real repository. **
2. Adjustable autonomy.** For example, while iterating on a multi-component UI and data-pipeline update on my **[projects](https://aviperera.com/projects/)**, the agent’s chat summary reported a clean pass—but inspecting the generated **implementation plan and browser screenshot Artifact** immediately showed it had silently altered a layout constraint and bypassed a validation check rather than fixing the underlying state bug. Without the Artifact trail, that regression would have gone straight into a commit. You choose how much the agent may do without asking, separately for code changes and terminal commands. Set it to ask first when the stakes are high, and let it run when they are not. The risk is a permissive default left in place, so I check it at the start of every project.**

3. Parallel agents are the point.** Running several agents on separate tasks, with Agent Manager tracking them, is where Antigravity earns its keep. Google’s 2.0 additions, including a /goal command that runs until a task is done, push this further, though I would test long unattended runs against your quota first.**

4. The browser agent closes the loop on front-end work.** An agent that can open your app, click through it and attach screenshots as evidence catches problems that code review alone misses.**

5. Model choice, with thinking levels and Gemini 4 specialisation.** Having fast iteration models like **Gemini 3.8 Flash** alongside the **Gemini 4** line (**Carbon** for heavy coding/agentic execution, **Neon** for high-throughput daily reasoning, and **Argon** on supported surfaces) plus **Claude Sonnet 5.5** and **Opus 5.5** on non-trial Pro and Ultra plans gives you real routing flexibility. Pairing per-task thinking levels (low, medium, high) with tiered routing—using a fast model to map a repository and Carbon or Opus 5.5 to review architectural diffs—is the most cost-effective workflow I run. Notably, Google’s own Antigravity CLI was the harness behind the Coding Agent Index benchmark I examined in my [Gemini 4 Carbon analysis](https://www.google.com/search?q=%23).

## What do I dislike about Antigravity?

My six complaints are product churn, quota opacity, restrictive terms, uneven model access, forced tool migration and weak data defaults. I would rather you hear them from a daily user than discover them mid-project.**

1. The product keeps moving under you.** The 19 May launch auto-updated some IDE users into a different app, Google has announced the Agent Manager will leave the IDE, and the company is telling developers to pair 2.0 with the editor of their choice. A platform you build workflows on needs a stable surface. This one has not offered that. Because my daily muscle memory is built around the classic VS Code-fork IDE—keeping code, terminal, Git diffs, and agent controls in one unified window—Google’s pivot to a separate editor-less 2.0 app feels like friction rather than an upgrade. Knowing that the Agent Manager inside the IDE is explicitly on borrowed time makes it hard to invest deeply in Antigravity-specific workspace conventions when the surface itself is being deprecated out from under you.**

2. The quota is a black box.** Google’s plans describe quota as generous or meaningful, refreshed every five hours or weekly, and publishes no token or prompt counts. It changed limits in March and again in May, raising Gemini limits threefold twice in a single week. Paid users reported lockouts of several days on Google’s own forum. As I read [Google’s plans post](https://antigravity.google/blog/changes-to-antigravity-plans/), Gemini models share one pool while third-party models draw on a separate fixed limit because of capacity constraints. When you cannot see the meter, you cannot plan a project around it. I have hit rate-limit walls mid-sprint when running parallel agents on heavier reasoning models. The cost is rarely just the waiting window—it is the context-switching penalty of freezing an active branch, exporting context to a fallback tool like Claude or a local CLI setup, and re-establishing state once the quota resets.**

3. The terms punish stepping outside Google’s tools.** Google’s terms say using third-party software to access the service can be grounds to suspend your Antigravity and Gemini CLI accounts. The Register reported that Google did exactly this in February to subscribers using tools such as OpenClaw, often without warning. That is Google’s right, and the rule is written down. It still means you cannot use your Antigravity login with Claude Code or similar tools, so use official interfaces or a paid API key, and keep the agent on a Google account separate from your email.**

4. Model access is fragmented by both tier and surface.** Claude 5.5 remains locked to non-trial paid plans, and the Free and Plus tiers lost Claude 4.6 and GPT-OSS-120b on 2 November. Worse for daily IDE users, Google treats the classic IDE as a second-class citizen when rolling out flagship Gemini 4 releases—leaving users to check whether Argon, Carbon, or Neon require switching into the 2.0 desktop app, CLI, or extensions. There are still no frontier OpenAI models, which makes commercial sense for Google but forces multi-model developers to keep a second harness open.**

5. The Gemini CLI is being replaced, not migrated.** The Pragmatic Engineer reports that the open-source Gemini CLI is giving way to the closed-source Antigravity CLI, with no migration path for settings, skills or MCP servers, and no support for the Agent Client Protocol that JetBrains and Zed use. If you built tooling around the old CLI, you are doing the migration yourself.**

6. The data defaults deserve a read.** On personal accounts, Google’s terms allow it to use your interactions to improve its products, and staff may review them unless you opt out in settings. More on that below.

## How much does Antigravity cost, and what do the quotas mean?

Antigravity is free to start and costs $20, $100 or $200 a month for more quota, bundled into Google’s AI plans. Google says the $100 Ultra plan gives five times Pro’s rate limit and the $200 plan twenty times, after cutting the top tier from $250. What Pro itself provides is never stated in numbers, so the multipliers are relative to an unknown base.

PlanPrice (US)Quota as Google describes itClaude 5.5Free$0Weekly refreshed quotaNoGoogle AI Plus$7.99 a monthGrouped with FreeNoGoogle AI Pro$20 a monthRefreshed every five hours up to a weekly limitNon-trial subscriptions onlyGoogle AI Ultra$100 a month5x Pro’s rate limitYesGoogle AI Ultra$200 a month20x Pro’s rate limitYesEnterprisePer seat or usage-basedClaude billed by tokens, with administrator opt-inYes

*The arithmetic is the one interesting thing in the pricing. Because the multipliers are Google’s own, you can work out what each plan costs per unit of rate limit.*

  
    Cost per Unit of Google AI Pro Rate Limit (USD / Month)
  
  
    
      
        **Google AI Pro** ($20/mo · 1× baseline)
        $20.00 / unit
      
      
        
      
    
    
      
        **Google AI Ultra** ($100/mo · 5× Pro limit)
        $20.00 / unit
      
      
        
      
    
    
      
        **Google AI Ultra** ($200/mo · 20× Pro limit)
        $10.00 / unit (Best Value)
      
      
        
      
    
  
  
    Figure 1. Effective monthly price per unit of Pro rate limit, derived from Google’s stated plan multipliers. Base unit volume remains unpublished.
  

*Figure 1. Monthly price divided by Google’s stated multiple of Pro’s rate limit.*

The $200 plan is the efficient one if you actually need the capacity: each unit of rate limit costs half what it does on Pro or the $100 plan. The catch is that nobody outside Google can say what a unit buys. Google itself warns, as reported at the 2.0 launch, that its new orchestration command reserved for the top tier can exhaust a weekly quota within a couple of tasks.

## Is Antigravity safe for client and sensitive work?

It can be, with settings and discipline, but a personal Antigravity account gives you fewer guarantees than enterprise buyers expect. Four issues matter.**

Data use.** As I read Google’s terms and FAQ, interactions on personal accounts can be used to improve Google’s products and reviewed by staff, with an opt-out in settings, while enterprise sign-ins through Google Cloud are not used to train its foundation models. Check the current wording for your account before you put anything confidential through it.**

Personal data and client confidentiality.** If an agent touches personal data, you remain accountable for it under UK GDPR and the Data Protection Act 2018, including the accountability principle in Article 5(2). Sending client or personal data to a consumer-tier tool without the right contract and impact assessment is your risk, not Google’s. The same applies to confidentiality clauses in client contracts.**

Hostile content and prompt injection.** An agent with a browser and a terminal can be steered by text on a web page or in a file. The OWASP list of [top risks for LLM applications](https://genai.owasp.org/llm-top-10/) ranks prompt injection first. Keep permissions narrow, and never let an agent with shell access browse untrusted pages unsupervised.**

Autonomy is a control, so use it as one.** Google’s terms put responsibility for whether an agent’s work fits its purpose on you. That is a reason to keep review prompts switched on wherever an error is expensive. It is the same principle that sits behind meaningful human control in autonomous weapons: the system should make the human decision easy to exercise, and you should not delegate it away by default. My wider position is on my [AI safety](https://aviperera.com/aisafety) page.

## Antigravity vs Cursor vs Claude Code

Antigravity is not better than Cursor or Claude Code across the board. It is the best fit if you want cheap parallel Gemini agents or already pay for Google AI Pro. I use Claude models heavily across my research and coding stack, so I weigh Antigravity against Claude Code from daily habit rather than brand loyalty.

AntigravityCursorClaude CodeBest forParallel agents, Gemini-first work, Google AI subscribersEditor-first review and implement loopsTerminal-first work with the newest Claude modelsEntry priceFree, then $20Free tier, then about $20From about $20 (no free tier)Top individual tiers$100 and $200About $60 and $200From about $100Quota styleFive-hour and weekly limits, no numbersMonthly pool metered at model pricesFive-hour session plus weekly capMain riskQuota swings, terms on third-party accessPool runs down faster on premium modelsWeekly cap, single model family

Check [Cursor’s pricing](https://cursor.com/pricing) and [Anthropic’s pricing](https://claude.com/pricing) before buying, because both change often. My practical rule: use Antigravity for breadth and parallelism, keep a second tool for the weeks your quota is gone, and do not tie critical work to a single vendor’s goodwill.

## Who should use Antigravity, and who should not?

Use it if you want a free or cheap agent to prototype fast, run several agents at once, schedule recurring agent work, or you already pay for Google AI Pro. Skip it as your only tool if you need predictable monthly costs, the newest non-Google models on day one, or a stable surface for a team workflow. If you handle regulated or client data, use an enterprise route with proper contracts rather than a personal account.

## How I review tools, and how I will handle sponsorship

I review tools I actually use, I score them against published criteria, and I will label any commercial relationship clearly. Every review states how long I have used the product, what plan I paid for and what I could not test. Scores follow the rubric above, with weights shown. If a vendor sponsors a post, the post says so at the top, the vendor does not approve the verdict, and I will keep the criticism in. I will correct errors openly and date every update.**

This is also a legal baseline. In the UK, the advertising code requires marketing to be obviously identifiable, and the Advertising Standards Authority expects sponsored content to carry a clear label such as #ad. The Digital Markets, Competition and Consumers Act 2024 also prohibits fake or concealed reviews. In the US, the FTC’s Endorsement Guides require material connections to be disclosed. Readers and sponsors both benefit from a reviewer who follows those rules without being asked.

I plan to review more of the AI tools and platforms in my daily stack. Next in this series, I will run the same rubric across the rest of my daily research and engineering stack: Claude** (and Claude Code), **NotebookLM**, **Obsidian** for local-first research pipelines, **Vercel and Cloudflare** for deployment, and **ATLAS.ti** for qualitative policy coding. If you want a specific tool covered, tell me through my [contact](https://aviperera.com/contact) page.

## Verdict

Antigravity is a genuinely good workspace for orchestrating agents, spoiled by a product that Google keeps rebuilding while users build on it. I would recommend it with two conditions: keep a fallback tool, and treat the quota, the terms and the data settings as part of the product rather than fine print. If Google publishes real quota numbers, stabilises the surfaces and keeps the Agent Manager where its users work, this score goes up. I will update this review when any of those happen.

## Frequently Asked Questions (FAQ)

**What is Google Antigravity?** Google Antigravity is Google’s agent-first development platform, launched on 18 November 2025. It now comprises the 2.0 desktop app, a CLI, an SDK and the original IDE.

**What is the difference between Antigravity 2.0 and the Antigravity IDE?** Antigravity 2.0, launched on 19 May 2026, is a standalone agent app with no code editor. The IDE is the original VS Code-based editor, and Google says it will remove the Agent Manager from it in a future release.

**Is Google Antigravity free?** Yes, with a weekly quota Google does not quantify. Paid quota comes with Google AI plans at $20, $100 or $200 a month, and from 2 November the free tier loses Claude 4.6 and GPT-OSS-120b.

**Does Antigravity support Claude Opus 5.5?** Yes, on non-trial Google AI Pro, Ultra and Enterprise plans. Free and Plus accounts are not listed as eligible for Claude 5.5.

**Can Google suspend my Antigravity account?** Yes. Google’s terms say accessing the service through third-party tools can lead to suspension of your Antigravity and Gemini CLI accounts, and The Register reported suspensions in February 2026.

**Is Antigravity good for multi-agent orchestration?** Yes. Parallel agents, Artifacts, scheduled tasks and adjustable autonomy make it one of the stronger options, though quota limits and product churn can interrupt long workflows.

**Which Gemini 4 models work in Google Antigravity?** As of December 2026, Antigravity sits across Google’s Gemini 4 family—including **Gemini 4 Carbon** (benchmarked directly on the Antigravity CLI), **Gemini 4 Neon**, and **Gemini 4 Argon**—alongside **Gemini 3.8 Flash**. Exact availability depends on both your Google AI plan tier and whether you use the classic IDE, the 2.0 desktop app, or the CLI.

## Sources

- Google, [Introducing Google Antigravity 2.0](https://antigravity.google/blog/introducing-google-antigravity-2-0), 19 May 2026

- Google, [Changes to Antigravity plans](https://antigravity.google/blog/changes-to-antigravity-plans/), 19 May 2026

- Google, [Antigravity model documentation](https://antigravity.google/docs/models)

- The Pragmatic Engineer, [Antigravity 2.0 takes IDE out of its new IDE](https://blog.pragmaticengineer.com/the-pulse-antigravity-2-0-takes-ide-out-of-its-new-ide/), 11 June 2026

- The Register, [Google Antigravity falls to Earth](https://www.theregister.com/software/2026/02/23/google-antigravity-falls-to-earth-under-compute-burden/4676154), 23 February 2026

- The Register, [Users protest as Google Antigravity price floats upward](https://www.theregister.com/software/2026/03/12/users-protest-as-google-antigravity-price-floats-upward/5227776), 12 March 2026

- 9to5Google, [Google has tripled Gemini usage limits for Antigravity, twice](https://9to5google.com/2026/05/21/google-has-tripled-gemini-usage-limits-for-antigravity-twice/), 21 May 2026

- Google AI Developers Forum, [Weekly quota lockout reports](https://discuss.ai.google.dev/t/bug-antigravity-weekly-quota-system-completely-broken-4-day-lockouts-hitting-multiple-accounts-instantly/169969), June 2026

- The New Stack, [Hands-on with Antigravity](https://thenewstack.io/hands-on-with-antigravity-googles-newest-ai-coding-experiment/), 22 November 2025

- Artificial Analysis, [Gemini 4 Carbon is the new #1](https://artificialanalysis.ai/articles/gemini-4-carbon-new-number-1), 28 October 2026

- OWASP, [Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

- UK Parliament, [Digital Markets, Competition and Consumers Act 2024](https://www.legislation.gov.uk/ukpga/2024/13/contents)

- Advertising Standards Authority, [Advertising guidance](https://www.asa.org.uk/)

---

*Citation: Perera, Avi. "Google Antigravity Review: A Daily User’s Verdict on the Agent-First IDE, 2.0 and the CLI". aviperera.com, 2026. Web. <https://aviperera.com/google-antigravity-review/>*
