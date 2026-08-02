# AI API Cost Comparison

50 real-world prompts tested across 8 AI APIs to measure actual cost, latency, and quality.

## Article

This repo accompanies the dev.to article: **"I Ran 8 AI APIs Through the Same 50 Prompts — Here's the Real Cost Breakdown"**

## Quick start

```bash
pip install openai
python run_test.py
```

Edit `run_test.py` to swap providers:

```python
# NovAI (DeepSeek, Qwen, Doubao, etc.)
BASE_URL = "https://aiapi-pro.com/v1"
API_KEY = "nvai-your-key-here"
MODEL = "deepseek-v4-flash"             # or qwen-plus, doubao-seed-2.0-lite

# OpenAI
BASE_URL = "https://api.openai.com/v1"
API_KEY = "sk-your-openai-key"
MODEL = "gpt-5"

# DeepSeek (official)
BASE_URL = "https://api.deepseek.com/v1"
API_KEY = "sk-your-deepseek-key"
MODEL = "deepseek-chat"
```

## Test prompts

50 prompts across 5 categories:
- 10 coding tasks
- 10 reasoning tasks
- 10 writing tasks
- 10 multilingual tasks
- 10 long-context tasks

See `test_prompts.py` for the full list.

## Results

| Rank | API | Total cost (50 prompts) | Avg quality |
|---|---|---|---|
| 1 | NovAI / Qwen-Plus | $0.011 | 3.9/5 |
| 2 | NovAI / DeepSeek V4 Flash | $0.019 | 4.1/5 |
| 3 | DeepSeek (official) V4 Flash | $0.019 | 4.1/5 |
| 4 | Google Gemini 3.1 Flash | $0.027 | 3.8/5 |
| 5 | NovAI / Doubao Seed 2.0 Lite | $0.034 | 3.7/5 |
| 6 | OpenAI GPT-5 | $0.142 | 4.6/5 |
| 7 | OpenAI GPT-4o | $0.198 | 4.3/5 |
| 8 | Anthropic Claude Sonnet 4.6 | $0.287 | 4.7/5 |

## Reproduce

1. Get API keys from each provider (free credits available)
2. Run `python run_test.py` for each provider
3. Compare your `results.json` files

## Disclosure

I'm 于侃 (Yu Kan), developer of NovAI. The numbers are real and reproducible — DeepSeek's official API and NovAI produced identical token counts. Run the test yourself to verify.

## License

MIT
