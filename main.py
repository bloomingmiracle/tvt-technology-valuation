from data import (
    criterion_weights,
    regression_coefficients,
    criteria,
    royalty_rates
)
from calculations import (
    calculate_criterion_score,
    calculate_weighted_score,
    calculate_total_score,
    calculate_development_percentage,
    calculate_development_level,
    calculate_upfront_value,
    calculate_technology_value,
    get_royalty_rate
)


def get_valid_score(prompt):
    valid_scores = [0, 10, 20, 30, 40]

    while True:
        try:
            score = float(input(prompt))

            if score in valid_scores:
                return score
            else:
                print("Invalid score. Please enter 0, 10, 20, 30, or 40.")

        except ValueError:
            print("Invalid input. Please enter a number.")

def get_criterion_scores(criterion_key):
    criterion = criteria[criterion_key]

    print(f"\n{criterion['name']}:")

    scores = []

    for subcriterion in criterion["subcriteria"]:
        score = get_valid_score(
            f"Enter score for {subcriterion}: "
        )

        scores.append(score)

    return scores


# Score Input Sections
technical_capability_scores = get_criterion_scores(
    "technical_capability"
)

differentiation_scores = get_criterion_scores(
    "differentiation"
)

market_scores = get_criterion_scores(
    "market"
)

viability_scores = get_criterion_scores(
    "viability"
)


# Calculate raw scores

technical_raw = calculate_criterion_score(
    technical_capability_scores
)

differentiation_raw = calculate_criterion_score(
    differentiation_scores
)

market_raw = calculate_criterion_score(
    market_scores
)

viability_raw = calculate_criterion_score(
    viability_scores
)

# Apply criterion weights
technical_weighted = calculate_weighted_score(
    technical_raw,
    criterion_weights["technical_capability"]
)

differentiation_weighted = calculate_weighted_score(
    differentiation_raw,
    criterion_weights["differentiation"]
)

market_weighted = calculate_weighted_score(
    market_raw,
    criterion_weights["market"]
)

viability_weighted = calculate_weighted_score(
    viability_raw,
    criterion_weights["viability"]
)

# Calculate total TVT score

weighted_scores = [
    technical_weighted,
    differentiation_weighted,
    market_weighted,
    viability_weighted
]

total_score = calculate_total_score(weighted_scores)

# Calculate technology development percentage

development_percentage = calculate_development_percentage(
    total_score
)

# Calculate development level

development_level = calculate_development_level(
    development_percentage
)


# Get regression coefficients

coefficients = regression_coefficients["exact_sciences"]


# Calculate Up-front value

upfront_value = calculate_upfront_value(
    development_level,
    coefficients["a"],
    coefficients["b"]
)

# Calculate technology value

technology_value = calculate_technology_value(
    upfront_value
)

# Get royalty rate
print("\nRoyalty Categories:")

categories = list(royalty_rates.keys())

for index, category_name in enumerate(categories, start=1):
    print(f"{index} - {category_name}")


while True:
    try:
        choice = int(
            input("\nChoose a royalty category by number: ")
        )

        if 1 <= choice <= len(categories):
            category = categories[choice - 1]
            break
        else:
            print(
                f"Invalid choice. Please enter a number between 1 and {len(categories)}."
            )

    except ValueError:
        print("Invalid input. Please enter a number.")


royalty_rate = get_royalty_rate(category)


# Display results

print("Technical Capability raw score:", technical_raw)
print("Technical Capability weighted score:", technical_weighted)

print("Differentiation raw score:", differentiation_raw)
print("Differentiation weighted score:", differentiation_weighted)

print("Market raw score:", market_raw)
print("Market weighted score:", market_weighted)

print("Viability raw score:", viability_raw)
print("Viability weighted score:", viability_weighted)

print("Total TVT score:", total_score)
print("Technology development:", development_percentage, "%")

print("Development level:", development_level)
print("Up-front value:", upfront_value)

print("Technology value:", technology_value)
print("\nSelected category:", category)
print("Royalty rate:", royalty_rate * 100, "%")


