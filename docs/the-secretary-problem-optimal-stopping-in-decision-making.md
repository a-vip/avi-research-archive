---
title: "The Secretary Problem: Optimal Stopping in Decision Making"
slug: "the-secretary-problem-optimal-stopping-in-decision-making"
date: "2024-10-05T10:14:16"
author: "Avi Perera"
canonical_url: "https://aviperera.com/the-secretary-problem-optimal-stopping-in-decision-making/"
source: "https://aviperera.com"
---

<link rel="canonical" href="https://aviperera.com/the-secretary-problem-optimal-stopping-in-decision-making/" />

# The Secretary Problem: Optimal Stopping in Decision Making

> [!NOTE]
> **Canonical Source**: This dossier was authored by [Avi Perera](https://aviperera.com) and originally published at **[https://aviperera.com/the-secretary-problem-optimal-stopping-in-decision-making/](https://aviperera.com/the-secretary-problem-optimal-stopping-in-decision-making/)**.
> Published on `2024-10-05`.

---

In the realm of probability theory and decision making, few problems have captivated mathematicians, economists, and computer scientists quite like the **Secretary Problem**. Also known as the **Marriage Problem**, the **Sultan’s Dowry Problem**, or the **Optimal Stopping Problem**, this elegant mathematical puzzle offers insights into decision-making under uncertainty and has far-reaching applications in various fields.

1[🤔What is the Secretary Problem?](#what-is-the-secretary-problem)2[Mathematical Analysis of the Secretary Problem](#mathematical-analysis-of-the-secretary-problem)3[🧐Why the Secretary Problem’s optimal strategy works](#why-the-secretary-problem-s-optimal-strategy-works)4[Applications of the Secretary Problem](#applications-of-the-secretary-problem)5[Variations and Extensions of the Secretary Problem](#variations-and-extensions-of-the-secretary-problem)6[Real-World Implications and Ethical Considerations](#real-world-implications-and-ethical-considerations)7[🤖The Secretary Problem in the Age of AI and Big Data](#the-secretary-problem-in-the-age-of-ai-and-big-data)8[Conclusion: The Enduring Relevance of the Secretary Problem](#conclusion-the-enduring-relevance-of-the-secretary-problem)

## 🤔What is the Secretary Problem?

The Secretary Problem is a classic example of an optimal stopping problem. It addresses a fundamental question: **How do you know when to make a decision?**

### The Basic Scenario

Imagine you’re hiring a secretary (or choosing a spouse, in the Marriage Problem variant). The basic premises are:

- You must interview a known number of candidates, let’s say n.

- You interview the candidates one by one in random order.

- After each interview, you must decide whether to hire that candidate or not.

- If you reject a candidate, you cannot go back and hire them later.

- Your goal is to hire the best candidate overall.

The crux of the problem lies in the fact that you don’t know how good future candidates might be. So, when should you stop interviewing and make an offer?

## Mathematical Analysis of the Secretary Problem

The beauty of the Secretary Problem lies in its mathematical elegance. Let’s delve into the analysis.

### The Optimal Strategy

Surprisingly, there exists an optimal strategy for this problem, which maximizes the probability of selecting the best candidate. The strategy is:

- Interview and reject the first n/*e* candidates (where *e* is the mathematical constant approximately equal to **2.71828**).

- After that, hire the first candidate who is better than all the candidates you’ve seen so far.

### The Mathematics Behind the Strategy

The derivation of this strategy involves some sophisticated probability theory, but the intuition is straightforward:

- By rejecting the first n/*e* candidates, you gather information about the quality of the candidate pool.

- After this point, you have a good benchmark against which to compare future candidates.

- The probability of success using this strategy approaches 1/*e* (approximately 37%) as n becomes large.

A study published in the journal “[Algorithms](#references)” provides a rigorous mathematical proof of this optimal strategy.

## 🧐Why the Secretary Problem’s optimal strategy works

Here’s my analysis:

## Applications of the Secretary Problem

The Secretary Problem is far more than a theoretical curiosity. Its principles have found applications in various fields:

### 1. Human Resources and Recruitment

The most obvious application is in hiring processes. While real-world hiring is more complex, the problem highlights the trade-off between gathering information and making timely decisions.

### 2. Financial Markets

In finance, the problem relates to deciding when to buy or sell assets. For instance, when should a trader sell a stock to maximize profit?

### 3. Real Estate

Homebuyers face a similar dilemma: How long should they search before making an offer, given that desirable properties might be snapped up quickly?

### 4. Online Dating

Modern dating apps present users with potential matches sequentially. The Secretary Problem offers insights into optimal strategies for choosing a partner.

### 5. Computational Resource Allocation

In computer science, the problem informs algorithms for resource allocation, particularly in cloud computing environments.

## Variations and Extensions of the Secretary Problem

The classic Secretary Problem has spawned numerous variations, each offering new insights:

### 1. The Infinite Secretary Problem

What if the number of candidates is unknown or infinite? This variation leads to different optimal strategies.

### 2. The Game-Theoretic Secretary Problem

What if multiple employers are competing for the same pool of candidates? This introduces game-theoretic considerations.

### 3. The Secretary Problem with Interviews

If you can recall previously rejected candidates, but at a cost, how does this change the optimal strategy?

### 4. The Postdoc Problem

A variation where the goal is to maximize the expected rank of the chosen candidate, not just select the best one.

## Real-World Implications and Ethical Considerations

While the Secretary Problem offers valuable insights, applying its principles to real-world scenarios requires careful consideration:

### Ethical Implications in Hiring

Rigidly applying the Secretary Problem’s strategy in actual hiring processes could lead to unfair treatment of early candidates. It’s crucial to balance theoretical optimality with ethical considerations and legal requirements.

### Psychological Factors

Human decision-makers often deviate from optimal strategies due to cognitive biases. For instance, the “status quo bias” might make people reluctant to reject early good candidates, even if it’s statistically optimal to do so.

### Incomplete Information

In reality, decision-makers often have partial information about the quality of future candidates, unlike in the idealized problem. This can significantly alter optimal strategies.

## 🤖The Secretary Problem in the Age of AI and Big Data

As we enter an era of big data and artificial intelligence, the principles underlying the Secretary Problem are finding new relevance:

### AI in Decision Making

Machine learning algorithms often face sequential decision-making problems analogous to the Secretary Problem. Understanding these principles can lead to more efficient AI systems.

### Data-Driven Decision Making

With access to vast amounts of data, companies can make more informed decisions. However, the core dilemma of when to stop gathering information and make a decision remains relevant.

### Online Algorithms

In computer science, “online algorithms” that must make decisions with partial information often rely on principles similar to those in the Secretary Problem.

## Conclusion: The Enduring Relevance of the Secretary Problem

The Secretary Problem, despite its simplicity, continues to offer profound insights into decision-making under uncertainty. From its origins in pure mathematics, it has found applications in fields as diverse as economics, computer science, and even dating.

As we navigate an increasingly complex world filled with sequential decisions and incomplete information, the principles underlying the Secretary Problem remain as relevant as ever. Whether you’re a hiring manager, a stock trader, or simply someone trying to make better decisions in life, understanding this problem can provide valuable insights.

The next time you find yourself in a situation where you must make a sequence of yes-or-no decisions without the ability to go back, remember the Secretary Problem. While its optimal strategy might not always be directly applicable, the underlying principle – balancing the need for information with the need to make timely decisions – is universally valuable.

In an age of information overload, knowing when to stop searching and make a decision is perhaps more crucial than ever. The Secretary Problem, in its elegant simplicity, continues to light the way.

### References

[1] Ferguson, T.S. (1989). “Who Solved the Secretary Problem?” Statistical Science, 4(3), 282-289.
[2] Bearden, J.N. (2006). “A new secretary problem with rank-based selection and cardinal payoffs.” Journal of Mathematical Psychology, 50(1), 58-59.
[3] Freeman, P.R. (1983). “The Secretary Problem and Its Extensions: A Review.” International Statistical Review, 51(2), 189-206.
[4] Gasarch, W. (2020). “The Secretary Problem and other stopping rule problems.” Algorithms, 13(9), 211.
[5] Goldstein, D.G., et al. (2020). “Thinking inside the box: The reliance on compensatory simplifications when sampling from populations with non-compensatory base rates.” Organizational Behavior and Human Decision Processes, 160, 149-167.

---

*Citation: Perera, Avi. "The Secretary Problem: Optimal Stopping in Decision Making". aviperera.com, 2024. Web. <https://aviperera.com/the-secretary-problem-optimal-stopping-in-decision-making/>*
