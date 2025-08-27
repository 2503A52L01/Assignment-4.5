import json

def load_sample_emails():
    """Load sample emails from JSON file"""
    with open('email_classification_project/sample_emails.json', 'r') as file:
        data = json.load(file)
    return data['emails']

def create_few_shot_prompt(example_emails, target_email_text):
    """
    Create a few-shot prompt for email classification with multiple examples
    
    Args:
        example_emails (list): List of example emails with text and category
        target_email_text (str): The email content to classify
        
    Returns:
        str: Complete few-shot prompt
    """
    prompt = "Classify emails into one of these categories: Billing, Technical Support, Feedback, Others.\n\n"
    
    # Add examples
    for example in example_emails:
        prompt += f"Email: '{example['text']}'\n"
        prompt += f"Category: {example['category']}\n\n"
    
    # Add target email
    prompt += f"Now classify this email:\n"
    prompt += f"Email: '{target_email_text}'\n"
    prompt += "Category:"
    
    return prompt

def generate_few_shot_prompts():
    """Generate few-shot prompts using multiple examples"""
    emails = load_sample_emails()
    
    print("=" * 80)
    print("FEW-SHOT PROMPTING TECHNIQUE")
    print("=" * 80)
    print("Using multiple examples for few-shot learning:\n")
    
    # Use 4 emails as examples (covering all categories)
    example_emails = [emails[0], emails[1], emails[2], emails[3]]  # Billing, Tech Support, Feedback, Others
    
    # Test on first 5 emails for consistency
    for email in emails[4:9]:  # Test on emails 5-8
        prompt = create_few_shot_prompt(example_emails, email['text'])
        print(f"Email ID: {email['id']}")
        print(f"Actual Category: {email['category']}")
        print(f"Email: {email['text']}")
        print(f"Few-Shot Prompt:\n{prompt}")
        print("-" * 80)
        print()

def demonstrate_all_techniques():
    """Demonstrate all three prompting techniques"""
    emails = load_sample_emails()
    
    print("🎯 COMPARISON OF PROMPTING TECHNIQUES")
    print("=" * 80)
    
    # Test email for comparison
    test_email = emails[4]  # "There seems to be an error in my monthly subscription charge."
    
    print(f"Test Email: {test_email['text']}")
    print(f"Actual Category: {test_email['category']}")
    print()
    
    # Zero-shot
    zero_shot_prompt = f"""Classify the following email into one of the following categories: Billing, Technical Support, Feedback, Others.

Email: '{test_email['text']}'

Category:"""
    
    print("ZERO-SHOT PROMPT:")
    print(zero_shot_prompt)
    print()
    
    # One-shot (using first email as example)
    one_shot_prompt = f"""Classify emails into one of these categories: Billing, Technical Support, Feedback, Others.

Example:
Email: '{emails[0]['text']}'
Category: {emails[0]['category']}

Now classify this email:
Email: '{test_email['text']}'
Category:"""
    
    print("ONE-SHOT PROMPT:")
    print(one_shot_prompt)
    print()
    
    # Few-shot (using multiple examples)
    few_shot_examples = [emails[0], emails[1], emails[2]]
    few_shot_prompt = "Classify emails into one of these categories: Billing, Technical Support, Feedback, Others.\n\n"
    
    for example in few_shot_examples:
        few_shot_prompt += f"Email: '{example['text']}'\n"
        few_shot_prompt += f"Category: {example['category']}\n\n"
    
    few_shot_prompt += f"Now classify this email:\n"
    few_shot_prompt += f"Email: '{test_email['text']}'\n"
    few_shot_prompt += "Category:"
    
    print("FEW-SHOT PROMPT:")
    print(few_shot_prompt)

if __name__ == "__main__":
    generate_few_shot_prompts()
    print("\n" + "=" * 80)
    demonstrate_all_techniques()
