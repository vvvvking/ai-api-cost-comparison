"""
Run 50 prompts through an OpenAI-compatible API and measure cost.
Usage: python run_test.py
"""
from openai import OpenAI
import time, json

# === CONFIGURATION ===
# Swap these to test different providers
BASE_URL = "https://aiapi-pro.com/v1"  # or https://api.openai.com/v1, https://api.deepseek.com/v1
API_KEY = "nvai-your-key-here"          # or sk-your-openai-key, sk-your-deepseek-key
MODEL = "deepseek-v4-flash"             # or gpt-5, claude-sonnet-4.6, etc.

# Pricing ($/1M tokens) — update from official pricing pages
INPUT_PRICE = 0.14   # deepseek-v4-flash
OUTPUT_PRICE = 0.28

from test_prompts import PROMPTS

client = OpenAI(base_url=BASE_URL, api_key=API_KEY)

results = []
for i, prompt in enumerate(PROMPTS):
    start = time.time()
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
        )
        latency = time.time() - start
        results.append({
            "prompt_num": i + 1,
            "input_tokens": response.usage.prompt_tokens,
            "output_tokens": response.usage.completion_tokens,
            "latency_ms": round(latency * 1000),
            "response": response.choices[0].message.content,
        })
        print(f"[{i+1}/50] in={response.usage.prompt_tokens} out={response.usage.completion_tokens} {latency:.2f}s")
    except Exception as e:
        print(f"[{i+1}/50] ERROR: {e}")

# Calculate totals
total_input = sum(r["input_tokens"] for r in results)
total_output = sum(r["output_tokens"] for r in results)
total_cost = (total_input * INPUT_PRICE + total_output * OUTPUT_PRICE) / 1_000_000
avg_latency = sum(r["latency_ms"] for r in results) / len(results)

print(f"\n{'='*50}")
print(f"Model: {MODEL}")
print(f"Prompts: {len(results)}/50 succeeded")
print(f"Total input tokens:  {total_input:,}")
print(f"Total output tokens: {total_output:,}")
print(f"Total cost: ${total_cost:.4f}")
print(f"Avg latency: {avg_latency:.0f}ms")
print(f"{'='*50}")

# Save results
with open("results.json", "w") as f:
    json.dump({
        "model": MODEL,
        "base_url": BASE_URL,
        "input_price": INPUT_PRICE,
        "output_price": OUTPUT_PRICE,
        "total_prompts": len(results),
        "total_input_tokens": total_input,
        "total_output_tokens": total_output,
        "total_cost": total_cost,
        "avg_latency_ms": avg_latency,
        "results": results,
    }, f, indent=2)
print(f"\nResults saved to results.json")
