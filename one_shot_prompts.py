import json

def load_sample_emails():
    """Load sample emails from JSON file"""
    with open('email_classification_project/sample_emails.json', 'r') as file:
        data = json.load(file)
    return data['emails']

def create_one_shot_prompt(example_email, target_email_text):
    """
    Create a one-shot prompt for email classification with one example
    
    Args:
        example_email (dict): Example email with text and category
        target_email_text (str): The email content to classify
        
    Returns:
        str: Complete one-shot prompt
    """
    prompt = f"""Classify emails into one of these categories: Billing, Technical Support, Feedback, Others.

Example:
Email: '{example_email['text']}'
Category: {example_email['category']}

Now classify this email:
Email: '{target_email_text}'
Category:"""
    
    return prompt

def generate_one_shot_prompts():
    """Generate one-shot prompts for all sample emails using first email as example"""
    emails = load_sample_emails()
    
    print("=" * 80)
    print("ONE-SHOT PROMPTING TECHNIQUE")
    print("=" * 80)
    print("Using first email as example for one-shot learning:\n")
    
    example_email = emails[0]  # Use first email as the example
    
    for email in emails[1:6]:  # Start from the second email and limit to 5
        prompt = create_one_shot_prompt(example_email, email['text'])
        print(f"Email ID: {email['id']}")
        print(f"Actual Category: {email['category']}")
        print(f"Email: {email['text']}")
        print(f"One-Shot Prompt:\n{prompt}")
        print("-" * 80)
        print()

if __name__ == "__main__":
    generate_one_shot_prompts()
