import joblib
def classify_into_categories(complaint):

    loaded_model = joblib.load("GBC_Classifier.pkl")

    categories = [
        "Delivery Delay", "Payment Issue", "Product Quality", "Order Cancellation", "Account Access Issue",
        "Customer Service", "Refund Request", "Shipping Damage", "Missing Items", "Wrong Item Received",
        "Product Not as Described", "Positive Review", "Website Bugs", "Order Tracking Problem", "Other",
        "Payment Issues", "Delivery Issues", "Product Issues", "Account Issues", "Customer Support Issues",
        "Refund Issues", "Shipping Issues", "Order Issues", "Complaint Issues", "Quality Issues", "Service Issues",
        "Tracking Issues", "Negative Feedback", "Tech Support", "Refund Problems", "Shipping Problems",
        "Product Defects", "Payment Problems", "Service Complaints", "Product Complaints", "Website Issues",
        "Order Problems", "Customer Problems", "Refund Delays", "Shipping Delays", "Product Returns",
    ]

    group_mapping = {
        "Payment Issues": ["Payment Issue", "Refund Request"],
        "Delivery Issues": ["Delivery Delay", "Shipping Damage"],
        "Product Issues": ["Product Quality", "Wrong Item Received", "Product Not as Described", "Product Defects"],
        "Account Issues": ["Account Access Issue", "Order Cancellation", "Missing Items"],
        "Customer Support Issues": ["Customer Service", "Complaint Issues", "Tech Support"],
        "Refund Issues": ["Refund Problems", "Refund Delays"],
        "Shipping Issues": ["Shipping Problems", "Shipping Delays"],
        "Product Complaints": ["Product Returns"],
        "Service Complaints": ["Service Issues"],
        "Order Issues": ["Order Problems", "Order Tracking Problem"],
        "Negative Feedback": ["Negative Feedback"],
        "Website Issues": ["Website Bugs", "Order Tracking Problem"]
    }

    X_new_complaint = [
        complaint
    ]

    y_pred_new_complaint = loaded_model.predict(X_new_complaint)

    category_keywords = {
        "Delivery Delay": ["delay", "late", "arrive", "arriving", "delivery"],
        "Payment Issue": ["payment", "pay", "card", "checkout", "charge", "billing"],
        "Payment Issues": ["payment", "pay", "card", "checkout", "charge", "billing"],
        "Refund Request": ["refund", "return money", "money back"],
        "Refund Issues": ["refund", "return money", "money back"],
        "Refund Delays": ["refund", "delayed", "delay"],
        "Product Quality": ["quality", "defect", "broken", "damaged"],
        "Product Issues": ["product", "quality", "broken", "damaged"],
        "Product Defects": ["defect", "broken", "faulty"],
        "Product Complaints": ["product", "item"],
        "Product Returns": ["return", "exchange"],
        "Shipping Damage": ["damaged", "broken", "crushed"],
        "Shipping Delays": ["shipping", "delay", "late"],
        "Shipping Issues": ["shipping", "delivery", "courier"],
        "Website Issues": ["website", "site", "online", "crash", "error", "checkout"],
        "Website Bugs": ["bug", "error", "glitch", "crash"],
        "Order Problems": ["order", "purchase", "checkout"],
        "Order Issues": ["order", "purchase", "checkout"],
        "Order Tracking Problem": ["track", "tracking"],
        "Account Issues": ["account", "login", "sign in", "password"],
        "Account Access Issue": ["account", "login", "sign in", "password"],
        "Customer Support Issues": ["support", "customer", "service", "help"],
        "Customer Service": ["support", "service", "agent"],
        "Complaint Issues": ["complaint"],
        "Tech Support": ["tech", "technical", "system"],
        "Negative Feedback": ["bad", "terrible", "awful", "horrible", "frustrating"],
        "Service Complaints": ["service"],
        "Payment Problems": ["payment", "billing", "charge"],
        "Delivery Issues": ["delivery", "shipping", "courier"],
        "Delivery Delay": ["delivery", "delay", "late"],
    }

    y_pred_labels = []
    for label_set in y_pred_new_complaint:
        predicted_labels = []
        
        for j in range(len(label_set)):
            try:
                if label_set[j] == 1:
                    category_label = categories[j]
                    if category_label not in predicted_labels:
                        predicted_labels.append(category_label)
            except:
                pass
        for group, group_categories in group_mapping.items():
            if all(categories.index(cat) in [i for i, x in enumerate(label_set) if x == 1] for cat in group_categories):
                if group not in predicted_labels:
                    predicted_labels.append(group)

        y_pred_labels = predicted_labels

    # Prioritize categories whose keywords appear in the complaint text
    complaint_text = complaint.lower()
    label_scores = []
    seen_labels = []
    for label in y_pred_labels:
        if label in seen_labels:
            continue
        seen_labels.append(label)
        keywords = category_keywords.get(label, [])
        score = sum(1 for keyword in keywords if keyword in complaint_text)
        label_scores.append((label, score))

    # Sort by keyword score (desc) while preserving original order for ties
    label_scores.sort(key=lambda item: (-item[1], seen_labels.index(item[0])))

    prioritized = [label for label, score in label_scores if score > 0]
    fallback = [label for label, score in label_scores if score == 0]

    final_labels = prioritized + fallback

    if not final_labels:
        final_labels = y_pred_labels

    # Limit to the top 5 categories for clarity
    return final_labels[:5]
