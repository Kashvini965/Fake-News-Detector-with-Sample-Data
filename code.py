from transformers import pipeline
classifier = pipeline("sentiment-analysis")
def detect_fake_news(text):
   result = classifier(text)
   label = result[0]['label']
    
    if label == "POSITIVE":
        print("News appears to be: REAL")
    else:
        print("News appears to be: FAKE")
news1 = "Scientists discovered a new vaccine that can cure a rare disease."
news2= "Government announces new education policy for students."
print("News:", news1)
detect_fake_news(news1)
print("\nNews:", news2)
detect_fake_news(news2)

