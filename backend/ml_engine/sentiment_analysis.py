import random

HAS_TRANSFORMERS = False
sentiment_pipeline = None

def load_model():
    """Lazy loads the transformers model to prevent blocking startup."""
    global sentiment_pipeline, HAS_TRANSFORMERS
    if sentiment_pipeline is not None:
        return True
    
    try:
        from transformers import pipeline
        print("[AI] Loading FinBERT sentiment model (this may take a few minutes on first run)...")
        sentiment_pipeline = pipeline("sentiment-analysis", model="ProsusAI/finbert")
        HAS_TRANSFORMERS = True
        print("[AI] FinBERT model loaded successfully.")
        return True
    except Exception as e:
        print(f"WARNING: Could not load transformers/FinBERT: {e}")
        HAS_TRANSFORMERS = False
        return False

def calculate_average_sentiment(headlines):
    """
    Takes a list of news headlines and calculates an average sentiment score
    Ranges from -1.0 (very negative) to +1.0 (very positive).
    """
    if not headlines:
        return 0.0

    if load_model():
        try:
            results = sentiment_pipeline(headlines)
            total_score = 0
            for r in results:
                # FinBERT returns labels: "positive", "negative", "neutral"
                label = r['label']
                score = r['score']
                if label == 'positive':
                    total_score += score
                elif label == 'negative':
                    total_score -= score
            
            return round(total_score / len(results), 2)
        except Exception as e:
            print(f"Error during FinBERT inference: {e}")
            return 0.0 # Return neutral if inference fails
    else:
        print("FinBERT model not available. Returning neutral sentiment.")
        return 0.0
