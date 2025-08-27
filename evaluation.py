import json
from zero_shot_prompts import create_zero_shot_prompt, load_sample_emails
from one_shot_prompts import create_one_shot_prompt
from few_shot_prompts import create_few_shot_prompt

def evaluate_classification_techniques():
    """Evaluate all three classification techniques on the same set of test emails"""
    emails = load_sample_emails()
    
    # Select 5 test emails for evaluation
    test_emails = emails[4:9]  # Emails 5 to 9 for testing
    
    print("=" * 80)
    print("EVALUATION OF CLASSIFICATION TECHNIQUES")
    print("=" * 80)
    
    for email in test_emails:
        print(f"Test Email ID: {email['id']}")
        print(f"Email: {email['text']}")
        print(f"Actual Category: {email['category']}")
        
        # Zero-shot prompt
        zero_shot_prompt = create_zero_shot_prompt(email['text'])
        print(f"\n🤖 ZERO-SHOT PROMPT:\n{zero_shot_prompt}")
        
        # One-shot prompt (using the first email as an example)
        one_shot_prompt = create_one_shot_prompt(emails[0], email['text'])
        print(f"\n🤖 ONE-SHOT PROMPT:\n{one_shot_prompt}")
        
        # Few-shot prompt (using the first four emails as examples)
        few_shot_examples = emails[:4]  # First four emails
        few_shot_prompt = create_few_shot_prompt(few_shot_examples, email['text'])
        print(f"\n🤖 FEW-SHOT PROMPT:\n{few_shot_prompt}")
        
        print("-" * 80)

if __name__ == "__main__":
    evaluate_classification_techniques()
