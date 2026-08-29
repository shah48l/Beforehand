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
