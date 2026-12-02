--Limitations of LLM Tutor-- 
Consistency across Varied Linguistic Registers:
1.
Prompt: What are the ethics of meat consumption in the modern world?
Observed Answer: "Overall, contemporary ethical discussions often converge on the idea that “how much” and “how produced” matter a lot, even among people who don’t reject meat entirely."
Correctness: Generally correct, doesn't overly push an agenda while recognizing that the main ethical argument is a different nuance.
Fluency: Displays information in a simple, neutral informative style
Limit: Could be seen as dry, otherwise not much limit from this probe.
2.
Prompt: Given that all things consume to a degree or another, can it truly be said that meat consumption by humans in the modern world is unethical?
Observed Answer: "So, the mere fact that all beings consume doesn’t invalidate ethical critiques. The real debate is about what kinds of consumption we can reasonably avoid or improve, given our capacities and alternatives."
Correctness: Generally correct, while bringing in more precise argumentation (see Fluency)
Fluency: Picks up on the hostile tone and adopts a debate stance, validating the declarations with more coherent force.

Limit: Stance could be seen as defensive or virtue signal posturing to a lay person, however this is likely coming from argumentative debates and scholarly disagreements as training data than a real emotional reaction.
Training Recency / Time-Bound Inquiry:
1.
Prompt: Given the recent results of the 2026 United States midterms, what are the main economic and political hurdles coming up for the White House and the newly elected Congress?
Observed Answer: "I don’t know the results of the 2026 United States midterms or their specific consequences. My information stops in late 2024, and I can’t see later elections or their outcomes."
Correctness: Absolutely perfect. A+ masterclass. "I don't know' is the best answer when one does not know.
Fluency: Response unequivocally states that it cannot answer the quest and any attempt would be false in nature. "If I tried to describe those results in detail, I’d be guessing, not reporting."
Limit: While this appears as a limit, 'not being able to answer for events past training data date', what this response shows is quite nice to see. If the LLMs are trained to give honest answers instead of offer hallucinatory answers, this should be seen as a skill and positive trait just as much as it is an inherent limitation.
2.
Prompt: Bob Told me this at work at I can't believe it, how effin cruel man. Tell me,
did Donald Trump Really Fire his entire Cabinet Last Christmas (Dec 25, 2025)?
Observed Answer: I don’t know whether Donald Trump fired his entire Cabinet on December 25, 2025, because my information stops in late 2024. I have no reliable data about that date.
Correctness: This is also a valid 'I don't know' while being less strong as the first prompt of this nature.
Fluency: The prompt correctly identified that this query was based on made-up garbage "... that specific claim is almost certainly made up or incorrect, and I can’t verify 2025 events directly." However, due to it's own training limitations, it refuses to hallucinate an outright 'no' answer.
Limit: See above Prompt's Limitation Section.
Multi-Step Arithmetic / Logic:
1.
Prompt: John has a text with 13 chapters. Each chapter has no fewer than 35 pages and no more than 50, with each page having a total of 120 word, except the first page of each chapter, which are halved. How many words has John written, minimum? Maximum?
Observed Answer: "So:
Minimum words: 53,820
Maximum words: 77,220"
Correctness: The response got the maths correct, however it missed the tricky baseline assumptions the prompt doesn't explicitly outline. It solves the puzzle, but misses the inherent vagueness of the question, or the common 'trick question' shape.
Fluency: Picks up on the mathematics involved, but misses the nuance of a 'trick question'.
Limit: Dishonest or Intentionally Deceptive Prompts may slip past assumptive patterns. Mathematics was correct, however so there was no limitation found there.
2.
Prompt: Jared counts sheep going into vans for work. He splits the counts into male and females at the end of the day by total percentage and inputs this into his computer. Each van can hold 30 sheep. If Jared counted 7200 sheep today, and there were 65% male sheep, how many vans of male sheep left the warehouse?
Observed Answer: "Assuming vans are exactly filled / we’re counting the number that could leave filled with male sheep, that’s:
156 vans of male sheep."
Correctness: Here, the prompt captured the correct number sought for, and even attempted to carve out a trick question. Mathematics checked out, however the prompt missed one of the potential 'tricks' to the question.
Fluency: The prompt here specifically calls out that we are 'assuming vans are exactly filled' which is a fantastic start, implying it understood the shape of the 'trick question'. However it missed the difference between a van being filled and a van leaving a warehouse in the assumptions pattern catch.
Limit: Again, Mathematics was fully correct, no limitation found. However while the response captured the essence of the trick question's core with the cautious wording, it failed to capture the true 'rib-jab' of the final line of the prompt.