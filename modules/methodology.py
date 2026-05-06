"""
Methodology extractor: datasets, models, and evaluation metrics from paper text.
Uses spaCy NLP + regex heuristics.
"""
import re


# Common dataset names
KNOWN_DATASETS = [
    "imagenet", "cifar-10", "cifar-100", "mnist", "coco", "voc", "pascal",
    "squad", "glue", "superglue", "wikitext", "common crawl", "librispeech",
    "openimages", "celeba", "kinetics", "ucf101", "modelnet", "shapenet",
    "reddit", "twitter", "amazon reviews", "yelp", "imdb", "sst", "ag news",
    "pubmed", "mimic", "chestx-ray", "fitzpatrick", "ham10000", "brats",
    "widerface", "lfw", "vggface", "youtube-8m", "activitynet",
    "ms coco", "vg", "visual genome", "conceptual captions",
]

# Common model architecture names
KNOWN_MODELS = [
    "bert", "gpt", "gpt-2", "gpt-3", "gpt-4", "llama", "mistral", "falcon",
    "t5", "roberta", "xlnet", "albert", "deberta", "electra",
    "resnet", "vgg", "alexnet", "inception", "densenet", "efficientnet",
    "mobilenet", "shufflenet", "squeezenet", "regnet", "convnext",
    "vit", "swin transformer", "deit", "mae", "clip", "dall-e",
    "unet", "segnet", "deeplab", "maskrcnn", "faster rcnn", "yolo",
    "transformer", "lstm", "gru", "rnn", "cnn", "autoencoder",
    "gan", "vae", "diffusion model", "stable diffusion",
    "random forest", "svm", "xgboost", "lightgbm", "catboost",
    "k-means", "dbscan", "pca", "tsne", "umap",
]

# Common metrics
KNOWN_METRICS = [
    "accuracy", "precision", "recall", "f1", "f1-score", "f1 score",
    "auc", "auroc", "roc", "ap", "map", "mean average precision",
    "bleu", "rouge", "meteor", "cider", "bertscore",
    "perplexity", "wer", "cer",
    "iou", "dice coefficient", "pixel accuracy", "miou",
    "mae", "mse", "rmse", "r2", "r-squared",
    "fps", "latency", "throughput", "flops", "parameters",
    "top-1 accuracy", "top-5 accuracy",
]


def _find_in_text(text: str, candidates: list[str]) -> list[str]:
    text_lower = text.lower()
    found = []
    for item in candidates:
        if item.lower() in text_lower:
            found.append(item.upper() if len(item) <= 5 else item.title())
    return list(dict.fromkeys(found))  # preserve order, remove dupes


def _extract_custom_datasets(text: str) -> list[str]:
    """Extracts dataset patterns not in the known list."""
    patterns = [
        r'\b([A-Z][A-Za-z0-9\-]+(?:Dataset|Corpus|Benchmark|DB))\b',
        r'\b([A-Z]{2,10})\s+(?:dataset|corpus|benchmark)\b',
    ]
    found = []
    for p in patterns:
        matches = re.findall(p, text)
        found.extend(matches)
    return list(dict.fromkeys(found))


def _extract_custom_metrics(text: str) -> list[str]:
    """Extracts metric values like 94.5% accuracy."""
    pattern = r'(\d+\.?\d*\s*%)\s*(?:accuracy|f1|precision|recall|bleu|rouge)'
    matches = re.findall(pattern, text, re.IGNORECASE)
    return matches


def extract_methodology(text: str) -> dict:
    """
    Extracts methodology information from a research paper.

    Returns:
        dict with keys: 'datasets', 'models', 'metrics', 'metric_values'
    """
    datasets = _find_in_text(text, KNOWN_DATASETS)
    custom_ds = _extract_custom_datasets(text)
    all_datasets = list(dict.fromkeys(datasets + custom_ds))

    models = _find_in_text(text, KNOWN_MODELS)
    metrics = _find_in_text(text, KNOWN_METRICS)
    metric_values = _extract_custom_metrics(text)

    return {
        "datasets": all_datasets[:10] if all_datasets else ["Not explicitly mentioned"],
        "models": models[:10] if models else ["Not explicitly mentioned"],
        "metrics": metrics[:10] if metrics else ["Not explicitly mentioned"],
        "metric_values": metric_values[:5],
    }
