import json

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

def generate_zero_shot_prompts():
    """Generate zero-shot prompts for all sample emails"""
    emails = load_sample_emails()
    
    print("=" * 80)
    print("ZERO-SHOT PROMPTING TECHNIQUE")
    print("=" * 80)
    print("Prompt Template: Classify the following email into one of the following categories: Billing, Technical Support, Feedback, Others.\n")
    
    for email in emails:
        prompt = create_zero_shot_prompt(email['text'])
        print(f"Email ID: {email['id']}")
        print(f"Actual Category: {email['category']}")
        print(f"Email: {email['text']}")
        print(f"Prompt:\n{prompt}")
        print("-" * 80)
        print()

if __name__ == "__main__":
    generate_zero_shot_prompts()
