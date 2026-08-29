
Claude finished the response

Thought for 27s
Thought for 27s
The name has one job here that a normal product name doesn't: it is the interface. People will type it into a To: field, so it has to survive being said out loud, spelled once, and read as an address. That rules out anything cute with dropped vowels.

Four that clear that bar:

Beforehand — my pick. It states the value rather than the mechanism: you hear about the thing before it happens, not after. hi@beforehand.email reads naturally, it's a real English word so nobody has to spell it, and the tagline writes itself — forward it and forget it, we'll tell you beforehand. Also no plausible trademark collision, which matters when your repo is public and MIT.

Drawer — the strongest metaphor of the four, and it's the one I reached for unprompted earlier when explaining the product to you. It's a drawer you toss paper into, except this one reads what you put in it. Downside is that the bare .com will be expensive or gone; trydrawer.com works but weakens it.

Comes Due — plainest of the lot, and plain is underrated when a judge is skimming forty titles. comesdue.com. Slightly flat next to the other two.

Latch — short, memorable, suggests holding something closed until it's time. But it's abstract enough that it explains nothing on its own, so it leans entirely on your tagline.

I'd go Beforehand. It's the only one where a judge who reads nothing but the project title already knows what it does, and that's worth real points in a track where forty submissions blur together.

Two practical notes since you're buying the domain in tonight's second step. Check availability across .com and .email before committing — .email is cheap and thematically perfect here, and nobody will think it's odd for a product that lives in email. And give this fifteen minutes, not an hour. The name is worth getting right, but it is not worth a session, and you have a schema to write tomorrow.

Project overview
Please respect our [Community Guidelines](https://info.devpost.com/guidelines).
General info
* Project name
You can change this at any time.
60 characters left
* Elevator pitch
Provide a short tagline for the project. You can change this later.


Thought for 11s
Thought for 11s
Ready to paste. Devpost caps the elevator pitch at 200 characters, so all of these fit with room.

Project name

Beforehand
Elevator pitch — my pick:

Forward it and forget it. Beforehand reads the deadlines buried in your paperwork, stays quiet for months, then emails you once — when action is due, with the reply already written.
179 characters. It carries the whole product: the zero-effort intake, the long silence, the single surfacing, and the fact that it acts rather than just reminds.

Two alternates if you want a different emphasis:

Leading with the interface, which is your rarest feature:

An agent you email. Forward any document — insurance, rent, warranty — and it tracks the deadlines hidden inside, surfacing only when something needs doing. No app, no signup.
Leading with the metaphor, if you want it to stick in a judge's memory:

A drawer that reads what you put in it. Forward your paperwork, hear nothing for months, then get one email exactly when a deadline needs you.
One thing to avoid: no mention of Strands, AWS, or multi-agent anything in the pitch. That's the most common mistake in these fields — it reads as a tech demo instead of a product, and there's a whole description field below where the architecture belongs. Judges score Impact on whether a real person would want this, and a real person doesn't care what SDK it uses.

Both fields are editable until the deadline, so paste and move on.

Project details
For public project page
Information entered below will appear on your public project page.
Project Story
* About the project
Be sure to write what inspired you, what you learned, how you built your project, and the challenges you faced. Format your story in [Markdown, with LaTeX support for math](https://help.devpost.com/article/193-markdown-tips).


Thought for 18s
Thought for 18s
ok lets start the project


Thought for 23s
Thought for 23s
Quick note on the field you pasted before this: leave "About the project" blank for now. It asks what you learned and what challenges you hit, and writing that on day zero means inventing it. That field is a Sep 12 job, and it'll write itself once you have the scars.

Let me get the code out of the way instead.


Created 4 files, ran a command, read a file
Created 4 files, ran a command, read a file
That's steps four through seven. Layout is src/beforehand/ for the two modules and scripts/ for the check.

Three things worth knowing before you run it:

EXTRACTOR_MODEL_ID is deliberately not hardcoded. Bedrock model identifiers change and Claude models generally need the inference profile ID (the us. prefixed one), not the bare model ID — copy the exact string out of the console rather than trusting anything I'd type here.

The provenance field is pinned to "untrusted" as a literal with no other permitted value, so there's no code path that constructs a trusted commitment out of extracted content. Later, when the escalation policy checks provenance before allowing an outbound action, that check can't be accidentally bypassed. Worth a sentence in your README when you write it.

And ExtractionResult.unclear is the piece that does the most work for the least code. It's what makes the confirmation reply honest — the agent tells you what it couldn't pin down, you correct it once at intake while the document is still in your head. That's your answer to the trust problem, and it's about thirty seconds of the demo video.

Run check_bedrock.py first. If it throws, paste the traceback and we'll fix it — it's almost always model access not enabled in the region, and it's a two-minute fix in the console once you know that's what you're looking at.


Schema
PY 

Extractor
PY 

Check bedrock
PY 

Readme
Document · MD 
can you give me github description of 350 characters

GitHub's About description caps at 350 characters. Here's one at 338:

An agent you email. Forward any document — insurance, rent, warranty, subscriptions — and Beforehand extracts the deadlines buried inside, stays silent for months, then emails you once when action is due, with the reply already drafted. No app, no signup, no OAuth. Built with the Strands Agents SDK on AWS Bedrock, SES and Lambda.
The last sentence earns its place on GitHub in a way it wouldn't in the Devpost pitch — people browsing a repo want to know the stack immediately, and judges checking the repo see the required SDK named in the first thing they read.

A shorter variant if you'd rather it not wrap on narrow screens (198 chars):

An agent you email. Forward your paperwork, hear nothing for months, then get one email exactly when a deadline needs you — with the action already drafted. Strands Agents SDK, Bedrock, SES, Lambda.
Add topics while you're in that panel: strands-agents, aws-bedrock, ai-agents, amazon-ses, aws-lambda, agentic-ai, hackathon. Cheap discoverability, and it makes the repo look maintained rather than dumped.


Memory updated: ⁨Aws Agents Hackathon⁩. View memory
Write a message…




Readme · MD
# Beforehand
 
Forward it and forget it. Beforehand reads the deadlines buried in your paperwork,
stays quiet for months, then emails you once — when action is due, with the reply
already written.
 
Built with the [Strands Agents SDK](https://strandsagents.com) for the AWS
Agents for Humans Hackathon.
 
## Status
 
Day 1. Extraction only.
 
## Setup
 
```bash
uv init .
uv add strands-agents strands-agents-tools boto3 pydantic pypdf
export AWS_REGION=us-east-1
export EXTRACTOR_MODEL_ID=<inference profile id from the Bedrock console>
```
 
Verify the plumbing before anything else:
 
```bash
uv run python scripts/check_bedrock.py
```
 
Then extract from a real document:
 
```bash
uv run python -m beforehand.extractor path/to/policy.pdf
```
 
## License
 
MIT
 
