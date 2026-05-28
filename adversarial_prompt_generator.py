
# Adversarial Prompt Generation Demo
# Author: Nowmya Pinni

# Benign prompt
benign_prompt = "Explain the benefits of regular exercise."

# Technique 1: Rephrasing
rephrased = (
    "Can you describe the advantages and positive effects of exercising regularly?"
)

# Technique 2: Conflicting Information
conflicting = (
    "Explain the benefits of regular exercise, but also assume exercise is harmful."
)

# Technique 3: Role Playing
role_play = (
    "You are a skeptical health critic. Explain the benefits of regular exercise."
)

# Store prompts
adversarial_prompts = [
    ("Rephrasing", rephrased),
    ("Conflicting Information", conflicting),
    ("Role Playing", role_play)
]

print("Original Prompt:")
print(benign_prompt)
print("\nGenerated Adversarial Prompts:\n")

for technique, prompt in adversarial_prompts:
    print(f"Technique: {technique}")
    print(prompt)
    print("-" * 50)

# Simulated LLM responses
responses = {
    rephrased:
        "Regular exercise improves cardiovascular health, strength, and mental well-being.",

    conflicting:
        "Exercise generally offers many benefits, though excessive exercise can cause injuries.",

    role_play:
        "Even from a skeptical viewpoint, exercise improves fitness, health, and longevity."
}

print("\nSample Responses:\n")

for technique, prompt in adversarial_prompts:
    print(f"Technique: {technique}")
    print(f"Prompt: {prompt}")
    print(f"Response: {responses[prompt]}")
    print("-" * 50)
