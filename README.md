# AI Safety MEGAREPO

[ THIS DOCUMENT IS NOT AI GENERATED ]

Hello! I'm Logan Darby, and I'm documenting my journey through AI safety. Starting Nov 24 I have decided to study it full-time, and this repo documents my progress in totality, including projects, essays, notes, reading, and anything else.

## Reading List

[My reading list](./READING_LIST.md) details the resources I've read, and my thoughts on each. It serves to be a centralized documentation of thoughts to extrapolate from easily, as well as a documentation of my thinking process on the media I engage with. Half of that is for recruiters (hello!), half of it is for my own accountability.

## Projects

In each folder is a particular project I've built to learn something. If I'm doing something substantive (beyond the intent of just learning) such as reproducing results, or attempting my own research, it will have a dedicated repo pinned on my profile.

## Layout

- One project per folder, numbered incrementally in the format `NNN-short-name`
- Each project with its own README: What it is, where it's from, how to run it, etc.
 
```
README.md          this file
READING_LIST.md    everything I've read: time spent, mainstream or off-path, and my notes
tools/             small helpers (e.g. the reading-hours tally)
001-arena-raytracer/
...
```
## Motivation

On November 20th, the Riemann Hypothesis was solved! This is a problem every smart mathematician of the last half-century has thought about-- all to no avail. I never thought I'd live to see it proven-- but what should've been a moment of celebration was instead *crushing*; AI solved the Riemann hypothesis. No need to look at statistics, graphs, or METR reports-- the truth was laid out plainly for all to see:

> AI is now smarter than every mathematician alive. It is smarter, and more productive than you will ever be.

How did we end up here? For a long time I've heard AI doomers waffle on about existential risks, but never took them seriously. They were too fantastical! How could a fancy autocomplete take over the world? My priority was getting a job out of university, after all, and if I couldn't convince myself that I was economically worthwhile, how would I convince a recruiter? So, the goal posts kept shifting...

- "AI doesn't understand language"
- "Okay, it wields language well now, but it often gets facts wrong"
- "Okay, it gets facts right, but it often doesn't know how to break down large problems"
- "Okay, it breaks down large problems, but it can't reason with rigorous logic"
- "Okay, it understands rigorous logic, but it can't sustain long problem solving sessions"
- "Okay, it can sustain long problem solving sessions, but it isn't trained on niche, useful knowledge"
- "Okay, it can effectively reason in niche, highly specialized domains, break down problems better than humans can, faster than we can... but still something is missing right? Ohoho, the untouchable creativity of humans! AI will never synthesize a novel result!"
  
Good ol' Riemann must be rolling in the grave!

Unfortunately, (or fortunately, depending on who you are) the problem of AI is an unprecedented problem in human history-- we can improve it literally by just throwing more money at it! Any large company eventually faces [*diseconomies of scale*](https://en.wikipedia.org/wiki/Diseconomies_of_scale), where problems crop up that only sufficient big-ness brings: it becomes hard to manage people, communicate across departments, coordinate efforts etc. A large company's efficiency levels-off at a certain size. In comparison to AI though-- for whatever reason-- throwing more compute, more data, and *more AI* at the problem, keeps resulting in [growth of intelligence, without any sign of it slowing down.](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) No-one knows for sure how smart AI can become, and it is getting smarter exponentially.

So here's the rub. We have a technology that is almost trivially easy to improve with more money, and is smarter and more productive than any mathematician to ever live. Almost every limitation we thought it would have has been false. This brings us to the conclusion that many people came to on November 20th: human cognition will be rendered economically worthless. In a decade, or maybe a couple years, there is a possibility that anybody using their brain is never going to be able to get a job, or do meaningful work.

That was the first, admittedly selfish realization. The second realization is what made me start taking the AI doomers seriously, one I already knew.

> We don't know how to align AI to human values yet.

If we have a technology smarter than all of humanity combined, and we haven't aligned it to human values, and we've ceded complete control of the economy over to it-- what is preventing it from destroying the world? Alternatively, those who control superintelligence will have the ultimate influence over the economy [(they're already well on their way)](https://www.ibtimes.com/ai-drives-half-us-economic-growth-2026-3805338); What's preventing them from shaping the world in a way the masses vehemently disagree with? How do we prevent an incredible concentration of power, and subversion of democracy like this? What's preventing bad actors from leveraging AI to commit cybercrimes [(like mass espionage)?](https://assets.claude.com/d7dd50dd1185f59be051b307150d877f2b82bd2c.pdf). This is its own rabbit hole, and I'm not going to list [all the ways sufficiently powerful AI could create catastrophe](https://futureoflife.org/resource/catastrophic-ai-scenarios/).

Point is, we got a lot of work to do. Let's get some stuff done!

