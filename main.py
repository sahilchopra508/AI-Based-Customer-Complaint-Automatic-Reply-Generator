from classify import classify_into_categories
from reply import generate_reply

def main():
    """Test the complaint classification and reply generation system"""
    
    print("Testing the Complaint Classification System")
    print("=" * 60)
    
    # Test complaints with different categories
    test_complaints = [
        #My order was delivered 3 days late and the package was damaged. Very disappointed!",
        #"I was charged twice for the same order. Please refund the duplicate charge immediately.",
        "The product I received is completely different from what was described. This is false advertising!",
        #"I can't log into my account. Keep getting error messages. Need help urgently!",
        #"The quality of the product is terrible. It broke after just one day of use.",
        #"Thank you for the excellent service! The product arrived on time and works perfectly.",
        #"I want to cancel my order but can't find the cancel button anywhere on the website.",
        #"The refund process is taking too long. It's been 2 weeks and still no money back.",
        #"Wrong item was delivered. I ordered a laptop but got a mouse instead.",
        #"The website keeps crashing when I try to checkout. Very frustrating experience."
    ]
    
    print(f"Testing with {len(test_complaints)} sample complaints...\n")
    
    for i, complaint in enumerate(test_complaints, 1):
        print(f"Test {i}: {complaint}")
        print("-" * 50)
        
        try:
            # Step 1: Classify the complaint
            print("Classifying complaint...")
            labels = classify_into_categories(complaint)
            print(f"Predicted categories: {labels}")
            
            # Step 2: Generate reply
            print("Generating reply...")
            reply = generate_reply(complaint, labels)
            print(f"Generated reply: {reply}")
            
        except Exception as e:
            print(f"Error processing complaint: {e}")
        
        print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
    print("Testing completed!")