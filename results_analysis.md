# Prompt Engineering Techniques Analysis

## Zero-Shot Prompting

### Technique Overview
Zero-shot prompting involves providing the LLM with a task description and input without any examples. The model must rely solely on its pre-trained knowledge to perform the classification.

### Prompt Template
```
Classify the following email into one of the following categories: Billing, Technical Support, Feedback, Others.

Email: '[EMAIL_TEXT]'

Category:
```

### Expected Behavior
- The LLM should analyze the email content and assign it to the most appropriate category
- Works best for straightforward, clearly defined emails
- May struggle with ambiguous or complex emails that require context

### Strengths
- Simple and straightforward to implement
- No need for example data
- Quick to set up and test

### Limitations
- May have lower accuracy for nuanced cases
- Relies heavily on the model's pre-existing knowledge
- No context or examples to guide the model

## Sample Email Analysis

### Email 1: "I have not received my invoice for last month."
- **Actual Category**: Billing
- **Expected Classification**: Billing (mentions invoice, which is clearly billing-related)

### Email 2: "My internet connection keeps dropping randomly throughout the day."
- **Actual Category**: Technical Support  
- **Expected Classification**: Technical Support (describes technical connectivity issue)

### Email 3: "I love your new mobile app interface! It's very user-friendly."
- **Actual Category**: Feedback
- **Expected Classification**: Feedback (positive comment about product)

### Email 4: "Can you please update my shipping address for future orders?"
- **Actual Category**: Others
- **Expected Classification**: Others (address update request doesn't fit other categories)

## Evaluation Metrics (To be measured)
- Accuracy: Percentage of correct classifications
- Precision: For each category, how many predicted positives were actual positives
- Recall: For each category, how many actual positives were correctly identified
- F1-Score: Harmonic mean of precision and recall
