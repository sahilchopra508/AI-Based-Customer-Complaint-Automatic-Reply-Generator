import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.multiclass import OneVsRestClassifier
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.pipeline import Pipeline


df = pd.read_csv("complaints_dataset.csv")

df["labels"] = df["labels"].apply(lambda x: x.split(","))

mlb = MultiLabelBinarizer()
Y = mlb.fit_transform(df["labels"])

X_train, X_test, Y_train, Y_test = train_test_split(
    df["complaint_text"], Y, test_size=0.2, random_state=42
)

pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(
        stop_words='english',
        max_features=5000,
        ngram_range=(1,2)  
            ("classifier", OneVsRestClassifier(
        GradientBoostingClassifier(
            n_estimators=200,
            random_state=42
        )
    ))
])


print("Training model with TF-IDF, please wait...")
pipeline.fit(X_train, Y_train)


score = pipeline.score(X_test, Y_test)
print("Model Accuracy:", score)


joblib.dump(pipeline, "GBC_Classifier.pkl")

print("Training complete! TF-IDF model saved as GBC_Classifier.pkl")
