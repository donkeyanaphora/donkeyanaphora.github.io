---
title: "Extra-Ordinary Language"
description: "An exploration of literary and creative intelligence and things I wish language models did better."
slug: "article3"
date: "2026-01-11"
draft: false
image: "https://donkeyanaphora.github.io/assets/images/thumbnail.png"
---

# 🎭 Extra-Ordinary Language 

**COLLINS WESTNEDGE**  
*JAN 11, 2026*

## Introduction

I've been thinking about a conversation I had with a former colleague about language that defies ordinary usage. More specifically, expressions that challenge or subvert our expectations of meaning and usage and yet carry high degrees of intentionality and depth.

When Kafka wrote "A cage went in search of a bird," he created something that on the surface seems impossible and yet expresses a profound and insidious truth. Current AI systems, for all their linguistic sophistication, rarely produce such language spontaneously. They excel at coherent, informative prose but seem to struggle with and even suppress the kind of intentional violations that define great literature.

In this post, I'm dog-earing these thoughts to revisit later. The aim here is to understand what makes these expressions work and more critically, the mechanisms by which models may surface or suppress them.

## Literary Examples

> So they lov'd, as love in twain  
> Had the essence but in one;  
> Two distincts, division none:  
> Number there in love was slain.  
>   
> Hearts remote, yet not asunder;  
> Distance and no space was seen  
> Twixt this Turtle and his queen  
>   
> — *Shakespeare, **The Phoenix and the Turtle***

> A cage went in search of a bird.  
>   
> — *Kafka, **Aphorisms***

> You must go on. I can't go on. I'll go on.
>
> — *Beckett, **The Unnamable***

> Merry and tragical! Tedious and brief!  
> That is, hot ice and wondrous strange snow.  
> How shall we find the concord of this discord?  
>   
> — *Shakespeare, **A Midsummer Night’s Dream***


### Core Characteristics

Because of their intentionality and depth, I’m going to call these violations of “ordinary use” **extra-ordinary use**, or **ExO language**. They don’t obscure meaning; instead, they elucidate by way of contradiction or violated expectation

Take for example the Kafka quote, "a cage went in search of a bird," where the violated expectation is that cages don't search. However, despite this violation everything feels deliberate, thus leading the reader to consider other interpretations, things like "systems of confinement go looking for people to confine," etc. Though this interpretation provides a semantic resolution of sorts, most attempts to paraphrase diminishes the associative effects of the original, that is, there seems to be an irreducibility to each of these examples.

The purpose of this account is not to serve as a criteria or definition for ExO language, but to make the violation and its resolution explicit because I think this makes it easier to understand why base model objectives rooted in next token prediction or post-training strategies optimized on user preferences (helpfulness, coherence, etc.) could steer models away from the qualities that make this language so interesting.

<!-- Because of their intentionality and depth, I’m going to call these violations of “ordinary use” **extra-ordinary use**, or **ExO language**. They don’t obscure meaning; instead, they elucidate by way of contradiction or violated expectation. These literary examples present a **literal semantic breakdown** in one domain that creates insightful or profound resonance in another (metaphorical, allegorical, or abstract). As I see it they all share the following features:

* **Surface-level anomaly**: under a literal reading, expectations are violated, (a cage can't search, distincts can't lack division etc).
* **Recoverability**: despite that violation or collapse, a coherent reading exists, i.e., there is some interpretation in which they resolve (e.g. two distincts, division none becomes two bodies one soul, a cage went in search of a bird expresses something akin to oppression seeking freedom).
* **Intent signal**: the violation feels deliberate and motivated within the larger context (separating ExO from nonsense or random experimentation). 
* **Irreducibility**: paraphrase diminishes the associative effects (the deviation is doing semantic work that a literal restatement can’t).

The purpose of this account is not to serve as a definition, but to make that fracture/violation and its resolution explicit thus clarifying how base model objectives rooted in next token prediction or post-training strategies optimized on user preferences (helpfulness, coherence, etc.) could steer models away from ExO language -->

<!-- It give examples of how these expressions *may* resolve through a figurative reinterpretation. Though the effect of which may be similar to ruining a joke by explaining it, alas... -->

<!-- * "Two distincts, division none" - two bodies, one soul
* "A cage went in search of a bird" - oppression seeks freedom
* "You must go on. I can't go on. I'll go on." - I don't choose to continue; it’s compulsory -->

<!-- In each case, the reader encounters a jarring violation of expectation that is only resolved through a figurative reinterpretation. As far as I can tell each -->

<!-- * **Surface-level anomaly**: under a literal reading, expectations are violated, (a cage can't search, distincts can't lack division etc).
* **Recoverability**: despite that violation or collapse, a coherent reading exists, i.e., there is some interpretation in which they resolve.
* **Intent signal**: the violation feels deliberate and motivated within the larger context.
* **Irreducibility**: paraphrase diminishes the associative effects (the deviation is doing semantic work that a literal restatement can’t). -->

<!-- Ultimately, these examples illustrate how expressions can fracture under a literal reading yet resolve in an imaginative one. The purpose of the notation is not to serve as a definition, but to make that fracture/violation explicit thus clarifying how base model objectives rooted in next token prediction or post-training strategies optimized on user preferences (helpfulness, coherence, etc.) could steer models away from ExO language. If we want systems that embrace deliberate, meaningful rule-bending, we’ll need objectives, benchmarks, or sampling techniques that more actively encourage it. -->

## Why Might Current AI Struggle Here?
Current language models face several systematic barriers to producing ExO language; at this point many of these are my own thoughts or fan theory rather than concrete fact, but nevertheless here they are: 

### Base Training
Though profound literature and instances of ExO exist in pre-training corpora (Project Gutenberg, Books1-3, etc), against which many base models like GPT and Llama have been tuned, it's statistically underrepresented. By definition, semantic violations are rare. Even within Pulitzer Prize winning articles, books, etc the instances of profound subversions of meaning and use (as impactful as they may be) are few and far between. That being said, even if a model encountered notable instances of ExO language they are by definition violations of *ordinary usage*, the very pattern the model is optimizing *towards*. Given the prefix "That is, hot" the continuation " ice" is unlikely, lying on the tail end of the distribution for the proposed words to come. From a decoding perspective sequences like "hot ice" are absolutely possible, but not probable, so then what sort of sampling strategy could surface them?

At this point the easiest way to turn the improbable into probable (as in the case of "hot ice" or "I can't go on, I'll go on") is to condition the model on the exact instances in which they have *already* occurred. Insofar as we care about seeing ExO on the page our job here is done, but if we care about the generation of *new* forms of ExO, new intentional rule breaking, e.g., the meaningful violations that extend beyond imitation, we have made no progress. 

ExO sequences are in fact hiding somewhere in the set of possible generations, but the question remains what objectives or sampling techniques could possibly surface them? This might be as good a time as any to question the very foundation, the model architecture, and at the very least consider whether next token prediction is even the right framework for ExO language. For example, does it make sense to say that we cogitate left to right one word at a time, and then make some sort of value judgement accept/reject on the final form these sequential trajectories? Or are there alternative strategies that may better align with our own ideation process?[^1] 

### Post-training
From a post-training perspective there are likely a few culprits or rather one culprit that hurts in different ways, preventing the emergence of ExO. The first of which is as simple as task absence, e.g., the under-representation of ExO demonstrations in the instruction/demonstration datasets upon which the base models we discussed earlier are further optimized. Honestly, what sort of standalone questions would even elicit a demonstration of intentional semantic rule breaking "please reshape my perspective of X?" 

My gut tells me that ExO emerges from a very different kind of language game, one that is culturally and historically situated[^2] and doesn't cleanly fit into the box of *instruction following* (a game whose economic utility maps more directly to an ROI). To further this point, I would argue that Kafka (or any writer, poet, activist) for that matter was not following an instruction. The aim was to subvert meaning, to reshape the linguistic pathways through which we talk and *think* about the world.[^3] Though you could argue that someone probably instructed Kafka to "write more of XYZ" or that speech writers are instructed to put some idea into the form of compelling rhetoric, but even so it's very hard to imagine these instructions stripped of the socio-political landscape in which they are motivated and dropped into some instruction/demonstration dataset. Just to be clear this isn't to say there's some irreducibly human or non-optimizable dimension of ExO, it's just unclear to me what it would look like.

Before moving onto the next topic in post-training it's worth reiterating our point from earlier about ExO expressions like "hot ice" surfacing as our prior gets closer to the original passage in which it occurs:

| Context | P("ice") |
|---------|----------|
| "That is, hot ___" | ▪○○○○ |
| "Tedious and brief! That is, hot ___" | ▪▪▪○○ |
| [Full Shakespeare]... "hot ___" | ▪▪▪▪▪ |
<br>

<!-- The model is only ever predicting a single word ahead, but as that prior more closely resembles the excerpt in which our target word occurred the probability increases. This is why I mentioned sampling techniques earlier because they offer an alternative to building up that prior, instead focusing on strategies to leverage the information we have about the distribution to pick words that may not be the most likely. -->

From an optimization standpoint, the model is only ever rewarded/penalized for predicting a single word (token) ahead. As the conditioning context grows closer to the original passage in which a target word occurred, the probability mass assigned to that word increases. This is why I mentioned sampling techniques earlier because they offer an alternative over building up that prior, instead focusing on strategies to leverage the information we have about the distribution to pick words that may not be the most likely.[^4]

However, the question remains how would we sample for ExO, and what recipe could we concoct (based on token probability masses) to reliably produce instances of it. Overall, these strategies can't encode "take a low probability path here, because it *will* conceptually or rhetorically pay off later" because as the table illustrates there is no notion of later. But what if we could learn one? 

This brings us to RLHF (and preference optimization more broadly), a strategy by which we aren't just conditioning on some previously seen ExO prior, but incorporating information about where individual token choices *may* take us. It's important to disclose that the shift is not that the model stops being a next-token predictor, it's that we train it using feedback that is defined over the entire sequence. 

The reward model has seen complete sequences and encodes information about how these trajectories resolve. But the base model still has to learn which token-level decisions lead to this reward. The effect feels like pruning a tree, until the probability mass for a given token is concentrated around tokens that take us in directions humans tend to prefer. 
<!-- 
This seems like an interesting way to overcome the hurdles we discussed earlier, however, there remains one major issue: we are still playing the wrong language game. As interesting as optimization toward something as ineffable as human preference may be, it's still rooted in a context that doesn't quite fit ExO, primarily because it's the context in which preferences map to coherence, rule following, legibility, helpfulness, etc.  -->

This seems like an interesting way to overcome the hurdles we discussed earlier, however, a deeper problem remains: aren't we still playing the wrong language game? As interesting as optimization toward something as ineffable as human preference may be, it's still rooted in a context that doesn't quite fit ExO, a context in which preferences likely map to coherence, rule-following, legibility, helpfulness, etc.

## Closing Thoughts

<!-- Just because models can exhibit surprisal or violate semantic expectations (under certain constraints) doesn't mean they possess the ability to do so meaningfully. Ultimately, the goal is to understand whether machines can develop the kind of novel, conceptual re-framings that define ExO language and whether evaluation frameworks that recognize this kind of rhetorical force when it emerges are even feasible. or are we chasing hot ice and wonderous strange snow 

In short, we need benchmarks and methodologies that do not suppress, but instead reward "wondrous strange snow."[^5] are there objectives that can reward these types of generations, or  -->
<!-- whether any such benchmarks or methodologies that do not suppress, but instead reward "wondrous strange snow." -->

Getting a model to violate semantic expectations is as easy as increasing the temperature parameter, but ensuring that the discord resolves meaningfully seems to be an open question.

When Theseus reads a play described as "merry and tragical, tedious and brief," he mockingly responds to the blatant paradox with "hot ice and wondrous strange snow," and then asks, "How shall we find concord of this discord?" I believe that's the central question here. What sort of training objectives, or evaluation frameworks (if any) can find that concord?[^5] 

## Key Resources

**Philosophy of Language & Logic**

* ⭐ [Richard Rorty, *Contingency, Irony, and Solidarity* (1989)](https://sites.pitt.edu/~rbrandom/Courses/Antirepresentationalism%20(2020)/Texts/rorty-contingency-irony-and-solidarity-1989.pdf) — PDF
* [Marta Abrusán, *Semantic Anomaly, Pragmatic Infelicity and Ungrammaticality* (2019)](https://hal.science/hal-02381339/file/Abrusan.SemanticAnomaly.Ungrammaticality.pdf) — PDF
* [Metaphor](https://plato.stanford.edu/entries/metaphor/) - *Stanford Encyclopedia of Philosophy*
* [Contradiction](https://plato.stanford.edu/entries/contradiction/) - *Stanford Encyclopedia of Philosophy*
* [Catachresis](https://en.wikipedia.org/wiki/Catachresis) - Wikipedia
* [Chiasmus](https://en.wikipedia.org/wiki/Chiasmus) - Wikipedia
* [Category Mistake](https://en.wikipedia.org/wiki/Category_mistake) - Wikipedia
* [Exformation](https://en.wikiversity.org/wiki/Information) - Wikiversity

**RLHF & Output Diversity**

* ⭐️ [Aligning language models to follow instructions](https://openai.com/index/instruction-following/) - *OpenAI*
* ⭐️ [Understanding the Effects of RLHF on LLM Generalisation and Diversity](https://openreview.net/pdf?id=PXD3FAVHJT) - *ICLR / OpenReview* 
* ⭐️ [Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?](https://arxiv.org/abs/2504.13837) - *arXiv* (Yue et al., 2025)
* [One fish, two fish, but not the whole sea: Alignment reduces language models’ conceptual diversity](https://aclanthology.org/2025.naacl-long.561.pdf) - *NAACL 2025*

**Fluid/Intelligence Reasoning**

* ⭐️ [On the Measure of Intelligence](https://arxiv.org/abs/1911.01547) - *arXiv* (Chollet, 2019)
* ⭐️ [Art or Artifice? Large Language Models and the False Promise of Creativity](https://dl.acm.org/doi/10.1145/3613904.3642731) - *CHI 2024* (Chakrabarty et al.)
* [Towards Benchmarking LLM Diversity & Creativity](https://gwern.net/creative-benchmark) - *Gwern.net*

**Sampling, Diversity & Generation Mechanics**

* ⭐️ [The Curious Case of Neural Text Degeneration](https://arxiv.org/abs/1904.09751) - *arXiv* (Holtzman et al., 2019)
  *(Introduces nucleus / top-p sampling)*

**Diffusion Based Approaches**

* ⭐ [Diffusion-LM Improves Controllable Text Generation](https://arxiv.org/abs/2205.14217) - *arXiv* (Li et al., 2022)
* [Simple and Effective Masked Diffusion Language Models (MDLM)](https://arxiv.org/abs/2406.07524) - *arXiv* (Sahoo et al., 2024)

[^1]: Diffusion-based text generation offers an alternative to autoregressive prediction, see resources section.

[^2]: **Sociological Influence:** How do we account for the way social and historical contexts shape judgments of novelty and creativity and is it a moving target?<br><br>
Novelty and creativity are often historically and socially situated. A good deal of what constitutes creativity and novelty is dependent on the historical context in which artistic expressions are judged. Citizen Kane, for example, is often cited as one of the greatest films of all time due to its innovative cinematography and storytelling. However, the cinematic innovations that define this film, such as Toland's use of depth of field, is now a staple in most introductory film courses. Fashion often follows a similar arc, innovative and fresh designs that mark the runway one season saturate the shelves of fast-fashion retailers the next.<br><br>
Though judgments about creativity and artistic merit are heavily influenced by the social and historical factors there is still a sense in which great works are able to stand the test of time. When evaluating creative intelligence, we must consider how social and historical contexts shape our aesthetic judgments and distinguish between those that are fleeting and those that endure.

[^3]: Rorty's *Contingency, Irony, and Solidarity* (1989) develops this idea at length, arguing that genuinely novel metaphors create new language games rather than play within existing ones.

[^4]: Holtzman et al.'s *The Curious Case of Neural Text Degeneration* (2019) explores this problem and introduces nucleus sampling as one approach.

[^5]: ⭐ *Thanks to my good friend Joshua for the stimulating convo, the amazing Shakespeare examples and great resources on literary devices + Richard Rorty. Also, to Noel for her core contributions and great convos on aesthetics, creativity, and intelligence*
