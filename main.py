import json
import os

def load_sample_emails():
    """Load sample emails from JSON file"""
    with open('email_classification_project/sample_emails.json', 'r') as file:
        data = json.load(file)
    return data['emails']

def create_zero_shot_prompt(email_text):
    """
    Create a zero-shot prompt for email classification
    
    Args:
        email_text (str): The email content to classify
        
    Returns:
        str: Complete zero-shot prompt
    """
    prompt = f"""Classify the following email into one of the following categories: Billing, Technical Support, Feedback, Others.

Email: '{email_text}'

Category:"""
    
    return prompt

def demonstrate_zero_shot_technique():
    """Demonstrate zero-shot prompting technique with sample emails"""
    emails = load_sample_emails()
    
    print("🔍 ZERO-SHOT PROMPT ENGINEERING DEMONSTRATION")
    print("=" * 60)
    print("Technique: Classifying emails without any examples")
    print("Categories: Billing, Technical Support, Feedback, Others")
    print("=" * 60)
    print()
    
    # Show the prompt template
    print("📋 PROMPT TEMPLATE:")
    print("Classify the following email into one of the following categories:")
    print("Billing, Technical Support, Feedback, Others.")
    print()
    print("Email: '[EMAIL_TEXT]'")
    print()
    print("Category:")
    print("-" * 60)
    print()
    
    # Demonstrate with a few examples
    demo_emails = [emails[0], emails[1], emails[2], emails[3]]
    
    for email in demo_emails:
        print(f"📧 EXAMPLE {email['id']}:")
        print(f"Actual Category: {email['category']}")
        print(f"Email: \"{email['text']}\"")
        print()
        
        prompt = create_zero_shot_prompt(email['text'])
        print("🤖 ZERO-SHOT PROMPT:")
        print(prompt)
        print()
        print("💡 Expected LLM Response: The LLM would analyze this email and")
        print(f"   likely classify it as: {email['category']}")
        print("-" * 60)
        print()

def show_all_sample_emails():
    """Display all sample emails with their categories"""
    emails = load_sample_emails()
    
    print("📊 COMPLETE SAMPLE EMAIL DATASET")
    print("=" * 60)
    for email in emails:
        print(f"ID: {email['id']}")
        print(f"Category: {email['category']}")
        print(f"Email: {email['text']}")
        print(f"Description: {email['description']}")
        print("-" * 40)

def demonstrate_one_shot_technique():
    """Demonstrate one-shot prompting technique"""
    emails = load_sample_emails()
    
    print("\n" + "🔍 ONE-SHOT PROMPT ENGINEERING DEMONSTRATION")
    print("=" * 60)
    print("Technique: Classifying emails with one example")
    print("=" * 60)
    print()
    
    example_email = emails[0]
    test_email = emails[4]
    
    print("📋 Example Email (Used for one-shot learning):")
    print(f"Email: \"{example_email['text']}\"")
    print(f"Category: {example_email['category']}")
    print()
    
    print("📧 Target Email to Classify:")
    print(f"Email: \"{test_email['text']}\"")
    print(f"Actual Category: {test_email['category']}")
    print()
    
    prompt = f"""Classify emails into one of these categories: Billing, Technical Support, Feedback, Others.

Example:
Email: '{example_email['text']}'
Category: {example_email['category']}

Now classify this email:
Email: '{test_email['text']}'
Category:"""
    
    print("🤖 ONE-SHOT PROMPT:")
    print(prompt)
    print()
    print("💡 Expected LLM Response: The LLM would use the example to understand")
    print("   the pattern and likely classify this as: Billing")
    print("-" * 60)

def demonstrate_few_shot_technique():
    """Demonstrate few-shot prompting technique"""
    emails = load_sample_emails()
    
    print("\n" + "🔍 FEW-SHOT PROMPT ENGINEERING DEMONSTRATION")
    print("=" * 60)
    print("Technique: Classifying emails with multiple examples")
    print("=" * 60)
    print()
    
    # Use examples from different categories
    example_emails = [emails[0], emails[1], emails[2]]  # Billing, Tech Support, Feedback
    test_email = emails[8]  # "Why was I charged twice for the same service?"
    
    print("📋 Example Emails (Used for few-shot learning):")
    for i, example in enumerate(example_emails, 1):
        print(f"{i}. Email: \"{example['text']}\"")
        print(f"   Category: {example['category']}")
    print()
    
    print("📧 Target Email to Classify:")
    print(f"Email: \"{test_email['text']}\"")
    print(f"Actual Category: {test_email['category']}")
    print()
    
    prompt = "Classify emails into one of these categories: Billing, Technical Support, Feedback, Others.\n\n"
    
    for example in example_emails:
        prompt += f"Email: '{example['text']}'\n"
        prompt += f"Category: {example['category']}\n\n"
    
    prompt += f"Now classify this email:\n"
    prompt += f"Email: '{test_email['text']}'\n"
    prompt += "Category:"
    
    print("🤖 FEW-SHOT PROMPT:")
    print(prompt)
    print()
    print("💡 Expected LLM Response: The LLM would use multiple examples to better")
    print("   understand the classification pattern and likely classify this as: Billing")
    print("-" * 60)

if __name__ == "__main__":
    print("🎯 Advanced Prompt Engineering: All Techniques")
    print()
    
    # Show complete dataset
    show_all_sample_emails()
    print()
    
    # Demonstrate all techniques
    demonstrate_zero_shot_technique()
    demonstrate_one_shot_technique()
    demonstrate_few_shot_technique()
    
    print("\n🎯 Next Steps:")
    print("1. Use these prompts with an LLM API (OpenAI, Anthropic, etc.)")
    print("2. Compare results across different models")
    print("3. Analyze accuracy and performance metrics for each technique")
    print("4. Implement API integration for automated classification")
