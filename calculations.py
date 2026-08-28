from data import (
    royalty_rates,
    criterion_weights,
    regression_coefficients,
    AVERAGE_CONTRACT_TIME,
    development_levels
)

def calculate_criterion_score(scores):
    valid_scores = [0, 10, 20, 30, 40]

    if len(scores) != 5:
        raise ValueError("A criterion must have exactly 5 scores.")

    for score in scores:
        if score not in valid_scores:
            raise ValueError(
                f"Invalid score: {score}. "
                "Scores must be 0, 10, 20, 30, or 40."
            )

    return sum(scores)


def calculate_weighted_score(raw_score, weight):
    return raw_score * weight

def calculate_total_score(weighted_scores):
    return sum(weighted_scores)

def calculate_development_percentage(total_score):
    maximum_score = 2600

    return (total_score / maximum_score) * 100

def calculate_development_level(development_percentage):
    percentage = int(development_percentage)

    return development_levels[percentage]


def calculate_upfront_value(development_level, a, b):
    return (a * development_level) + b

def calculate_technology_value(upfront_value):
    return upfront_value * AVERAGE_CONTRACT_TIME

def get_royalty_rate(category):
    return royalty_rates[category]