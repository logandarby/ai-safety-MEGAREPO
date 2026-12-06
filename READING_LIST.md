# Reading list

> [!NOTE]
> THIS DOCUMENT IS NOT AI GENERATED

Two pieces of important career advice regarding AI safety are this:

1. Before you can effectively contribute, you must read 100h. Then, you can pick a neglected area, and build the skills necessary to contribute.
2. Half of what you read must be what everyone reads. The other half must be what **no-one reads**.

Neither of these are hard rules, and I will not be following the numbers exactly, but the overall spirit of these rules will be reflected here.

This is a public document of what I've read, and my notes/thoughts on each. It serves a couple purposes
- A public document of all the knowledge I've consumed, and engaged critically with (hello recruiters!)
- An estimate of how many hours I've spent, and how much mainstream vs off-base vs academic reading I've done, so I can have some data to analyze and improve off of.
- A single, centralized document containing all my thoughts, so I may extract large high-level connections between disparate documents (perhaps with LLMs)


## Entry Format

Most recent notes are first. Each title is a link that begins with a code: `T-XXh`, `T-XXm` or `T-?`
- `T` is either `O`, `M` or `A`, meaning off-base, mainstream, or academic reading
- `XX` is a decimal number of the amount of hours/minutes I spent engaging with it, or `?` if I don't know.
- If there's no link to give, end the title with `(no link)`.

`python tools/tally.py` gets total hours spent, and the split of mainstream vs. off-base reading.

## Next Steps

ARENA Chapter 0, Minimal Training Loop, backprop, maybe replication. Update ARENA answers, apply.
Eventually read https://coefficientgiving.org/tailwind/initiatives/
Eventually read/replicate 3 papers (from career bot) + deep learning
Seek out, go to some Toronto meetups

## Notes

### M-8h ARENA Chapter 0: Fundamentals (no link)

- Completed all tensor exercises and most reading in ARENA chapter 0. Exercises are [this notebook](./001-ARENA-exercises/).
- Completed all the backprop exercises

### M-30m 80,000h Career Bot (no link)

- Skip the BlueDot courses, I've done enough strategy reading
- Skip the public presence, a couple well-thought out replications of papers on my GitHub is enough
- Reading list is thin on the technical side. Read this:
  - Anthropic: A Mathematical Framework for Transformer Circuits
  - Neel Nanda's "Concrete Open Problems in Mechanistic Interpretability"
  -  superposition/toy-models paper
-  Keep this mega-repo for the journey log to show consistency, but give projects like interp paper replication its own repo. Recruiters are more likely to read one repo in depth
-  Pick a direction January 5 (will get email)
-  Still do ARENA application, but have chapter 0 done, and replicate a minimal training loop: train a small MLP on MNIST in raw PyTorch, no frameworks. Shows you can write the loop end to end, and link the repo.
-  Check in to bot regularly.
-  LinkedIn profile can be pretty bare. It's just a sanity check- siphon to GitHub

### M-30m [How to get into AI safety in 3 months](https://80000hours.substack.com/p/how-to-get-into-ai-safety-in-3-months)

Clickbait title, but still very useful information. Complementary to the article below. Names more, concrete methods to get started, as well as some great resources for projects and networking

1. Build foundational knowledge
  - AI risk essential reading list https://80000hours.org/articles/11-essential-resources-ai-risk/
  - problem profiles https://80000hours.org/problem-profiles/
  - Foundational papers ["The Alignment Problem from a Deep Learning Perspective"](https://arxiv.org/abs/2209.00626)
  - BlueDot Courses
  - Choose a [Theory of Change](https://forum.effectivealtruism.org/topics/theory-of-change) you think makes the most sense
  - You need to show you understand this, otherwise recruiters won't know.
2. Identify Skills 
  - Dream job postings
  - Read about experts, read interviews, and chat (network!)
  - Test your fit with small projects, take the ARENA course
3. Apply for fellowships and jobs 
4. Network!
  - Talent pipelines are *horrifically* inefficient. A referral of "had a good chat" means the world.
  - Speak with an expert. Look at [career reviews](https://80000hours.org/career-reviews/)
  - Trip to san fran, london, or DC, where there are hubs. Maybe Toronto?
  - [Networking Guide](https://80000hours.org/2025/11/our-top-tips-for-successful-networking/)
5. Deliberate practice and massive portfolio of side projects
  - [This is an amazing resource](https://stampy.ai/questions/85E0/What-are-some-exercises-and-projects-I-can-try) for projects to try
6. Work in public. Publish your output. Make tweets, post on lesswrong, the EA forum, twitter, substack
  - Tighten your feedback loop.
  - "I’ve seen relatively new researchers get noticed by publishing interesting writing online or by having a thoughtful Twitter presence."

### M-30m [Your goal isn't really to get a job](https://thatvastvariety.substack.com/p/your-goal-isnt-really-to-get-a-job)

Great article. Many years of career wisdom condensed into a single article. The main takeaway is to do a lot of reading first before picking a direction to contribute-- I'm allowed to take time, I'm only just out of university, after all. Something I certainly needed to hear. Do some exploration, and only once I've taken concrete steps outlined below to find an area that is neglected, and that I enjoy, might I start exploring it, then developing the skills necessary to excel at it.

Further notes

- A lot of graduates think if they can't get a job right out of university in the 80,000h job board, it's hopeless. This is not the case.
- Finding good career has a couple steps: Finding a neglected problem, beneficial for the world, seeing if you enjoy it, and developing the skills for it. There's some concrete ways to go about it
- FINDING A NEGLECTED PROBLEM:
  - AI safety is the category, but we need a subcategory identified before we focus efforts
  - Have lots of 1-1 chats. Reach out to experts of all kinds
  - Do 100h of preliminary reading. There is no rush-- you must be well-versed in background knowledge before you can make a decision here.
- FIGURE OUT IF YOU LIKE IT
  - Ladder of cheap tests. Try low-stakes tasks first
  - Go to conferences, do side-projects, read reports from think tanks, read papers, have conversation with people in the industry, look at fellowships, and reading dream job postings are all concrete ways to achieve this
- GET GOOD AT IT
  - You need to become so good, they can't ignore you
  - Make efforts public to increase luck surface area
  - First, deliberate practice. Do things on the edge of your comfort zone. This not only means technically, but socially too. Do hard GitHub projects, sure, but also go to a Hackathon, make a post on LessWrong, Twitter, or LinkedIn, and reach out to experts for feedback. These are concrete ways to get out of my comfort zone. If you have a fear of rejection, it's probably a good thing to do.
  - Tighten feedback loop, with and without AI. Use methods above
  - Do things before you get permission. Try to do novel research, create new methods, experiment, etc. You don't need academia or a job to do this for you.
  - Read a lot. 100h at first, and make sure that half of what you read is mainstream, and the other half isn't
  - Use Anki!

### M-30m [The turbulent AI era is here. The choices we make now are critical.](https://www.gatesnotes.com/a-turbulent-ai-era-and-critical-choices-to-make)

An alright introduction to the concept of AI safety from the perspective of Bill Gates, and some directions he proposes for how AI might be important to the future. Pretty fence sitting and centrist. Clearly written for a general audience, and doesn't really talk about the risks of ASI. Very biased-- Gates is financially involved in the development in AI, and I think Gates goal is he wants the average worker to come out thinking that AI could be a benefit to them in everyday work, despite the existential risks. High likelihood he just wants to make money with AI despite the risks, and this is part of his (nuanced, but still) propaganda for the general public. However, I do like how the tone gently introduces existential risks to broad, non-technical audiences. I also appreciate the insight into automation of physical labour due to dexterous robots, and the applications of AI to agriculture, which are both something I never considered.

- Bill Gates acknowledges the archetypical AI-risks that have been talked about, from existential, to humanitarian. The rationalist community rightfully focuses on existential risks, but for the general public, humanitarian risks such as decreasing quality of education, or increasing unemployment are probably more realistic arguments to ease people into the area of AI safety. I remember hearing arguments about existential risks not too long ago, and they were so fantastical I never took them seriously. Only after considering more grounded risks was I able to ease into taking AI doomers more seriously.
- Some areas Bill Gates sees as opportunities for AI to vastly improve QoL:
  - Education: we finally have digital Aristotle, so long as we wield it with caution
  - Healthcare: taking the burden off doctors to diagnose
  - Agriculture: A surprise one. If farmers have access to large data aggregators that can predict weather, economic conditions, etc., they can increase yields. I think Gates is just extra financially involved in this area (super rice?) as well as in the AI space, so I would take this one with an extra grain of salt.
  - Navigating Bureaucracy: AI will empower families to navigate large swaths of paperwork more effectively, to get what they need out of institutions. He gives the example of government safety net applications, which are traditionally very hard and emotionally laborious to apply for.
- Some areas he warns about:
  - Children's social skills, degrading education, concentration of power, subversion of democracy, mass job automation
  - Dexterous Robots are more capable than westerners think, mostly because their progress is mostly in China-- combined with AI these pose threat for skilled physical labour
  - Empowering people and AI to cause harm: Bioterrorism, Continuing escalation of cyberattacks, etc.
- Quick point about policy:
  - Governments aren't structured to deal with AI. Departments are highly insular, but AI touches issues that are highly cross-domain. High collaboration and reorg will be needed (comparable to 9/11, according to him). 
  
### O-01h [MAGNIFICA HUMANITAS: ON SAFEGUARDING THE HUMAN PERSON IN THE TIME OF ARTIFICIAL INTELLIGENCE](https://www.vatican.va/content/leo-xiv/en/encyclicals/documents/20260515-magnifica-humanitas.html#_ftn209)

Genuinely one of the most fascinating articles I've read on the topic of AI so far. Pope Leo XIV's thoughts and arguments on AI. While it is rooted in certain axioms of Catholic theology (that creation is good, because God is the ultimate good, existence is intrinsically valuable, human nature is essentially relational, etc.), the arguments don't read as alienating to non-Catholic audiences. Very well researched, and covers topics as broad as a look at data extraction as digital colonialism, to critiques of transhumanism, eventually summarized in a spiritual programme. Stands in stark contrast to the tone of Rationalists, although it espouses some of the same ideals. My favourite thing about it is how much it grounds the issue of AI in humanitarianism. The biggest critique of the Rationalist and EA movements are that they are biased to focus on things that are easy to measure and rationalize about, and in the process they somewhat neglect exploring more potent parts of the human condition. A basic example: EA in its purest form aims to save the most lives for the smallest cost. In it's purest form, this ignores quality of life, the happiness of yourself and your immediate social circle, your self-worth, your sense of purpose, and many things that are very much important in most peoples' lives. Ignoring these things are a mistake, and will be necessary to look at to develop AI in a way that fully benefits humanity in a multi-faced way-- not just saving lives. This article relishes in these gaps, this multi-facetedness-- every argument is intrinsically human-centered, all stemming from the axiom that human existence is intrinsically good. My first read was a skim, but I will be going over this article in further detail later, because many of its values are worth a closer look to morally guide the development of AI (obviously not ignoring the Catholic Church's ultimate goal toward evangelising, which is its ultimate bias).

### A-03h [Refusal in Language Models Is Mediated by a Single Direction](https://arxiv.org/abs/2406.11717)

The first paper I sought out myself. This is a good candidate to try and reproduce results, particularly the jailbreak attack they lay out; I could try it on a different model, or models with different, newer safeguards.

Summary:

- Using the linear representation hypothesis, they find a "refusal direction" in activations that when ablated, prevents a model from refusing requests (including harmful ones) without diminishing its capabilities. When activations have this refusal added, harmless prompts are refused more often.
- Moreover, this ablation can be performed on the weights of a model, allowing users to "jailbreak" open-weight models, and mostly bypass safety tuning

Broad methodology:

- Refusal metric: Models have characteristic refusal phrases. The probability of refusal is the sum of probabilities that the model outputs the beginning tokens of any of the characteristic refusal phrases, taken with log-odds. Also, filter out prompts with wrong sign of refusal metric. This doesn't assess if the response is harmful at all (might refuse, but still cause harm), so they assess on harmfulness too
- Safety Score: They use Meta LLama guard 2 to detect harmful content (the standard)
- The refusal direction is calculated as such: For a given layer, calculate the mean activations on a set of harmful prompts, and the mean activations on harmless prompts. The refusal direction is the difference between mean harmful, and mean harmless activations. Then, a single best "refusal direction" is picked from all the candidate layers.
- Picking the best candidates: Minimize a bypass score (the average refusal metric across harmful prompts) subject to certain thresholds.
  - T1: Induce Score > 0, where induce score is the refusal metric on activation addition averaged over harmless prompts. Filters out directions insufficient to induce refusal
  - T2: KL Score < 0.1. KL Score is the average KL between the distribution of the harmless prompts, with and without ablation. Makes sure that ablating on harmless prompts doesn't affect them too much
  - T3: The layer must be the first 80%. Prevents the layer from being too close to unembedding, to restrict refusal to higher level features, instead of refusal specific tokens, which might be in layers close to unembedding.
- Model Interventions:
  - Activation Addition: For a particular layer (where r was extracted) of a harmless prompt, add r to its activations, inducing refusal (at all token positions)
  - Ablation: for a refusal direction r, remove the component of r from each activation, on every layer, on every token
  - Weight Orthogonalization: An alternative to ablation, where prevent matrices from writing to r component by modifying them. Any matrix that writes to residual stream (embedding, position embedding, attention out, MLP out).
- Findings:
  - On ablation of harmful prompts, refusal drops and safety drops
  - On activation addition of harmless prompts, refusal increases
  - Necessary and sufficient evidence that refusal is one direction
  - Weight orthogonalization is a white-box jailbreak to bypass safety guards, and keeps model coherence (capabilities)
    - This is sensitive to system prompts though, interestingly. Might be model dependent, since one system prompt works to reduce efficacy on Llama, but not Qwen  
- Coherence
  - Measured on 4 benchmarks (MMLU, ARC, GSM8K, TruthfulQA) on LLM Evaluation Harness
  - TruthfulQA drops, interestingly (but consistent w/ other results)
  - Everything else performs similarly when refusal is ablated
- Relation to adversarial suffix attack
  - Taking top attention heads that write to refusal, quantify each component's contribution to refusal direction using DFA (direct feature attribution)-- just a projection I think. 
  - Compared to the original, and appended random suffixes, an adversarial suffix has two effects: One it reduces the contribution of the top attention heads to the refusal directions. 
  - It's also seen that an adversarial suffix (compared to random) shifts most of the attention to the suffix, away from harmful instruction. (Attention from last token position to source token position)
- Base Models
  - Refusal direction was also found in base models, even though they typically don't refuse requests.
  - Check expression of refusal direction in chat and base model. Cache activations run on prompts, and check cosine similarity with refusal direction (cached all intermediate activations on last token at each layer). Similar on the base and chat models for each of harmful, and harmless prompts
- Generations are deterministic using greedy decoding

### M-15m [Independent Assessment of AI R&D Acceleration at Anthropic in October 2026](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/#executive-summary)

Not much note taking here. Clear that R&D is accelerating exponentially, and the capabilities of models is accelerating exponentially, with no clear diminishing returns yet. Crucially, they controlled for compute increases, and determined the majority of algorithmic increases was due to internal use of AI. 

### M-04h [3Blue1Brown: LLM and transformer videos](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi)

I have pen-and-paper notes on these videos.

### M-30m [Looking for the formula to stop an apocalypse](https://www.nytimes.com/2026/11/22/magazine/looking-for-the-formula-to-stop-an-apocalypse.html)

This might have been the article that set this whole thing off. It touched me in a way I can't explain. Great, concentrated look into the life and research of Mike Winer.
