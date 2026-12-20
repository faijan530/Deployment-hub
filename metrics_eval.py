import torch

from functools import lru_cache
from nltk.translate.bleu_score import sentence_bleu, SmoothingFunction
from rouge_score import rouge_scorer
from transformers import AutoTokenizer, AutoModelForCausalLM


def calculate_bleu(reference, generated):

    reference_tokens = [reference.lower().split()]
    generated_tokens = generated.lower().split()

    smoothing = SmoothingFunction().method1

    score = sentence_bleu(
        reference_tokens,
        generated_tokens,
        smoothing_function=smoothing
    )

    return round(score, 4)


def calculate_rouge(reference, generated):

    scorer = rouge_scorer.RougeScorer(
        ["rouge1", "rouge2", "rougeL"],
        use_stemmer=True
    )

    return scorer.score(reference, generated)


@lru_cache(maxsize=1)
def load_perplexity_model():

    model_name = "distilgpt2"

    tokenizer = AutoTokenizer.from_pretrained(model_name)

    model = AutoModelForCausalLM.from_pretrained(model_name)

    model.eval()

    return tokenizer, model


def calculate_perplexity(text):

    tokenizer, model = load_perplexity_model()

    inputs = tokenizer(text, return_tensors="pt")

    if inputs["input_ids"].shape[1] < 2:
        raise ValueError("Text must contain at least two tokens.")

    with torch.no_grad():

        outputs = model(
            **inputs,
            labels=inputs["input_ids"]
        )

    loss = outputs.loss

    perplexity = torch.exp(loss).item()

    return round(perplexity, 4)


def calculate_diversity(text):

    words = text.lower().split()

    if not words:
        return 0.0

    unique_words = set(words)

    diversity = len(unique_words) / len(words)

    return round(diversity, 4)


if __name__ == "__main__":

    reference = "The cat is sitting on the mat"

    generated = "The cat is sitting on the floor"

    print("========== BLEU EVALUATION ==========")

    bleu_score = calculate_bleu(reference, generated)

    print("Expected Answer:", reference)
    print("Generated Answer:", generated)
    print("BLEU Score:", bleu_score)

    print("\n========== ROUGE EVALUATION ==========")

    rouge_scores = calculate_rouge(reference, generated)

    for metric, score in rouge_scores.items():

        print(f"\n{metric.upper()}")
        print("Precision:", round(score.precision, 4))
        print("Recall:", round(score.recall, 4))
        print("F1 Score:", round(score.fmeasure, 4))

    print("\n========== PERPLEXITY EVALUATION ==========")

    text1 = "The sun rises in the east."

    text2 = "Computer banana sky running table."

    print("Text 1:", text1)
    print("Perplexity:", calculate_perplexity(text1))

    print("\nText 2:", text2)
    print("Perplexity:", calculate_perplexity(text2))

    print("\n========== DIVERSITY EVALUATION ==========")

    text1 = "Python is good Python is good Python is good"

    text2 = "Python is powerful flexible versatile and beginner-friendly"

    print("Text 1:", text1)
    print("Diversity Score:", calculate_diversity(text1))

    print("\nText 2:", text2)
    print("Diversity Score:", calculate_diversity(text2))