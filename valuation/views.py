from django.shortcuts import render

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

from data import (
    criterion_weights,
    regression_coefficients,
    royalty_rates,
    criteria
)

def home(request):
    return render(request, "valuation/home.html")


def evaluation(request):
    return render(request, "valuation/evaluation.html")


def help_page(request):
    return render(request, "valuation/help.html")


def results(request):

    if request.method != "POST":
        return render(request, "valuation/evaluation.html")

    try:

        # -------------------------
        # TECHNICAL CAPABILITY
        # -------------------------

        technical_scores = [
            int(request.POST["background"]),
            int(request.POST["relational_capital"]),
            int(request.POST["academic_production"]),
            int(request.POST["business_opportunities"]),
            int(request.POST["interaction_sharing"]),
        ]

        technical_raw = calculate_criterion_score(
            technical_scores
        )

        technical_weighted = calculate_weighted_score(
            technical_raw,
            criterion_weights["technical_capability"]
        )


        # -------------------------
        # DIFFERENTIATION
        # -------------------------

        differentiation_scores = [
            int(request.POST["critical_innovation"]),
            int(request.POST["protection"]),
            int(request.POST["partnerships"]),
            int(request.POST["application"]),
            int(request.POST["validations_tests"]),
        ]

        differentiation_raw = calculate_criterion_score(
            differentiation_scores
        )

        differentiation_weighted = calculate_weighted_score(
            differentiation_raw,
            criterion_weights["differentiation"]
        )


        # -------------------------
        # MARKET
        # -------------------------

        market_scores = [
            int(request.POST["market_identification"]),
            int(request.POST["barriers_commercialization"]),
            int(request.POST["scenarios"]),
            int(request.POST["environmental"]),
            int(request.POST["regulation"]),
        ]

        market_raw = calculate_criterion_score(
            market_scores
        )

        market_weighted = calculate_weighted_score(
            market_raw,
            criterion_weights["market"]
        )


        # -------------------------
        # VIABILITY
        # -------------------------

        viability_scores = [
            int(request.POST["operational"]),
            int(request.POST["inputs"]),
            int(request.POST["taxation"]),
            int(request.POST["payback_mta"]),
            int(request.POST["npv_irr"]),
        ]

        viability_raw = calculate_criterion_score(
            viability_scores
        )

        viability_weighted = calculate_weighted_score(
            viability_raw,
            criterion_weights["viability"]
        )


        # -------------------------
        # TOTAL SCORE
        # -------------------------

        weighted_scores = [
            technical_weighted,
            differentiation_weighted,
            market_weighted,
            viability_weighted
        ]

        total_score = calculate_total_score(
            weighted_scores
        )


        # -------------------------
        # DEVELOPMENT
        # -------------------------

        development_percentage = (
            calculate_development_percentage(
                total_score
            )
        )

        development_level = (
            calculate_development_level(
                development_percentage
            )
        )


        # -------------------------
        # REGRESSION
        # -------------------------

        coefficients = regression_coefficients[
            "exact_sciences"
        ]

        upfront_value = calculate_upfront_value(
            development_level,
            coefficients["a"],
            coefficients["b"]
        )

        technology_value = calculate_technology_value(
            upfront_value
        )


        # -------------------------
        # ROYALTY
        # -------------------------

        category = request.POST["royalty_category"]

        royalty_rate = get_royalty_rate(
            category
        )
        context = {
    # Technical Capability
    "technical_raw": technical_raw,
    "technical_weight": criterion_weights["technical_capability"],
    "technical_weighted": technical_weighted,

    # Differentiation
    "differentiation_raw": differentiation_raw,
    "differentiation_weight": criterion_weights["differentiation"],
    "differentiation_weighted": differentiation_weighted,

    # Market
    "market_raw": market_raw,
    "market_weight": criterion_weights["market"],
    "market_weighted": market_weighted,

    # Viability
    "viability_raw": viability_raw,
    "viability_weight": criterion_weights["viability"],
    "viability_weighted": viability_weighted,

    # Final score
    "total_score": total_score,

    # Development
    "development_percentage": development_percentage,
    "development_level": development_level,

    # Technology value
    "upfront_value": upfront_value,
    "technology_value": technology_value,

    # Royalty
    "category": category,
    "royalty_rate": royalty_rate * 100
}
       

        return render(
            request,
            "valuation/results.html",
            context
        )

    except (KeyError, ValueError) as error:

        return render(
            request,
            "valuation/evaluation.html",
            {
                "error": "Please complete all sections before calculating the results."
            }
        )

