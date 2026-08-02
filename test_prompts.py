"""
50 test prompts for AI API cost comparison.
Used in the dev.to article: "I Ran 8 AI APIs Through the Same 50 Prompts"
"""

PROMPTS = [
    # === 10 CODING TASKS ===
    "Write a Python function to merge two sorted linked lists",
    "Debug this code: def factorial(n): return n * factorial(n-1)",
    "Write a SQL query to find the top 5 customers by total order value",
    "Explain what this Rust error means: 'cannot borrow as mutable because it is also borrowed as immutable'",
    "Write a JavaScript function to debounce a callback",
    "Convert this Python loop to a list comprehension: result = []; for i in range(10): result.append(i**2)",
    "Write a regex to match email addresses",
    "Explain the difference between let, const, and var in JavaScript",
    "Write a Python function to check if a string is a palindrome",
    "Write a Dockerfile for a Node.js app",
    
    # === 10 REASONING TASKS ===
    "If a train travels 60 mph for 2 hours, then 80 mph for 3 hours, what is the average speed?",
    "Solve: A farmer has 100 meters of fence to enclose a rectangular field. What dimensions maximize the area?",
    "If all roses are flowers and some flowers fade quickly, can we conclude that some roses fade quickly?",
    "A bat and ball cost $1.10. The bat costs $1 more than the ball. How much is the ball?",
    "Explain the Monty Hall problem and why switching doors gives 2/3 probability",
    "If today is Wednesday, what day is it 100 days from now?",
    "How many ways can you arrange the letters in MISSISSIPPI?",
    "Prove that the square root of 2 is irrational",
    "What is the probability of getting at least one 6 when rolling two dice?",
    "Explain the birthday paradox",
    
    # === 10 WRITING TASKS ===
    "Write a blog intro about the future of AI in healthcare",
    "Draft a professional email declining a meeting invitation",
    "Write documentation for a REST API endpoint that creates a user",
    "Write a product description for a wireless charging pad",
    "Write a tweet thread about learning to code in 2026",
    "Write a LinkedIn post about a career transition from marketing to data science",
    "Write a short story opening set in a Mars colony",
    "Write a press release headline for a new electric vehicle",
    "Write a YouTube video script intro about meal prep for beginners",
    "Write a cold email to a potential SaaS client",
    
    # === 10 MULTILINGUAL TASKS ===
    "Translate to Chinese: 'The quick brown fox jumps over the lazy dog'",
    "Translate to English: '今天天气很好，我们去公园散步吧'",
    "Translate to Japanese: 'Thank you for your help'",
    "Translate to English: '日本の食べ物は美味しいです'",
    "Translate to Chinese: 'Artificial intelligence is transforming industries'",
    "Write a short paragraph in Chinese about your favorite food",
    "Translate to English: '失败是成功之母'",
    "Translate to Korean: 'Where is the nearest subway station?'",
    "Translate to English: '韩国的食物很好吃'",
    "Write a haiku in Japanese about autumn",
    
    # === 10 LONG-CONTEXT TASKS ===
    "Summarize the key points of renewable energy trends in 2026 in 3 bullet points",
    "Explain how transformer architecture works in 200 words",
    "Summarize the differences between SQL and NoSQL databases",
    "What are the main causes of climate change? List 5 with brief explanations",
    "Explain the CAP theorem and its implications for distributed systems",
    "What are the pros and cons of microservices vs monolith architecture?",
    "Summarize the IPv4 vs IPv6 transition challenges",
    "Explain how HTTPS works step by step",
    "What is the difference between machine learning and deep learning?",
    "Describe the software development lifecycle in 150 words",
]
