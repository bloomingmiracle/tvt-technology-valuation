royalty_rates = {
    "produção e distribuição de energia elétrica": 0.05,
    "petróleo e distribuição": 0.05,
    "transportes em ferro-carris urbanos": 0.05,
    "comunicações": 0.05,
    "automóveis, caminhões e congêneres": 0.05,
    "autopeças": 0.05,
    "pneumáticos": 0.05,
    "fertilizantes": 0.05,
    "produtos químicos básicos": 0.05,
    "ferro e aço": 0.05,
    "alumínio": 0.05,
    "transformadores, dínamos, geradores de energia": 0.05,
    "motores elétricos para fins industriais": 0.05,
    "equipamentos e aparelhos de telefone": 0.05,
    "tratores e combinações para agricultura": 0.05,
    "equipamentos e peças para indústria extrativas e de transformação": 0.05,
    "navios": 0.05,
    "equipamentos de navios": 0.05,

    "material de acondicionamento e embalagens": 0.04,
    "produtos alimentares": 0.04,
    "produtos químicos": 0.04,
    "tecidos, fios e linhas": 0.04,

    "calçados e semelhantes": 0.035,
    "artefatos de metais": 0.035,
    "artefatos de cimentos e amianto": 0.035,

    "material elétrico": 0.03,
    "máquinas e aparelhos de uso doméstico não considerados supérfluos": 0.03,
    "máquinas e aparelhos de escritórios": 0.03,
    "aparelhos destinados a fins científicos": 0.03,

    "artefatos de borracha e matéria plástica": 0.02,
    "artigos de barbear": 0.02,
    "pastas dentifrícias": 0.02,
    "sabonetes populares": 0.02,

    "outras indústrias de transformação": 0.01,
    "geral (sem patentes)": 0.01,
}

criterion_weights = {
    "technical_capability": 5,
    "differentiation": 4,
    "market": 3,
    "viability": 1,
}

regression_coefficients = {
    "exact_sciences": {
        "a": 25827,
        "b": -50981,
    }
}

AVERAGE_CONTRACT_TIME = 10.36

development_levels = {
        0: 0.99,
        1: 2.06,
        2: 2.13,
        3: 2.20,
        4: 2.27,
        5: 2.34,
        6: 2.41,
        7: 2.48,
        8: 2.55,
        9: 2.62,
        10: 2.69,
        11: 2.76,
        12: 2.83,
        13: 2.90,
        14: 2.97,
        15: 3.04,
        16: 3.11,
        17: 3.18,
        18: 3.25,
        19: 3.32,
        20: 3.39,
        21: 3.46,
        22: 3.53,
        23: 3.60,
        24: 3.67,
        25: 3.74,
        26: 3.81,
        27: 3.88,
        28: 3.95,
        29: 4.02,
        30: 4.09,
        31: 4.16,
        32: 4.23,
        33: 4.30,
        34: 4.37,
        35: 4.44,
        36: 4.51,
        37: 4.58,
        38: 4.65,
        39: 4.72,
        40: 4.79,
        41: 4.86,
        42: 4.93,
        43: 5.00,
        44: 5.07,
        45: 5.14,
        46: 5.21,
        47: 5.28,
        48: 5.35,
        49: 5.42,
        50: 5.49,
        51: 5.56,
        52: 5.63,
        53: 5.70,
        54: 5.77,
        55: 5.84,
        56: 5.91,
        57: 5.98,
        58: 6.05,
        59: 6.12,
        60: 6.19,
        61: 6.26,
        62: 6.33,
        63: 6.40,
        64: 6.47,
        65: 6.54,
        66: 6.61,
        67: 6.68,
        68: 6.75,
        69: 6.82,
        70: 6.89,
        71: 6.96,
        72: 7.03,
        73: 7.10,
        74: 7.17,
        75: 7.24,
        76: 7.31,
        77: 7.38,
        78: 7.45,
        79: 7.52,
        80: 7.59,
        81: 7.66,
        82: 7.73,
        83: 7.80,
        84: 7.87,
        85: 7.94,
        86: 8.01,
        87: 8.08,
        88: 8.15,
        89: 8.22,
        90: 8.29,
        91: 8.36,
        92: 8.43,
        93: 8.50,
        94: 8.57,
        95: 8.64,
        96: 8.71,
        97: 8.78,
        98: 8.85,
        99: 8.92,
        100: 8.99,
    }

criteria = {
    "technical_capability": {
        "name": "Technical Capability",
        "subcriteria": [
            "Background",
            "Relational Capital",
            "Academic Production",
            "Business Opportunities",
            "Interaction and Sharing"
        ]
    },

    "differentiation": {
        "name": "Differentiation",
        "subcriteria": [
            "Critical Innovation",
            "Protection",
            "Partnerships",
            "Application",
            "Validations and Tests"
        ]
    }, 

    "market": {
        "name": "Market",
        "subcriteria": [
            "Market Identification",
            "Barriers to Commercialization",
            "Scenarios",
            "Environmental",
            "Regulation"
        ]
    },

    "viability": {
        "name": "Viability",
        "subcriteria": [
            "Operational",
            "Inputs",
            "Taxation",
            "Payback and MTA (Minimum Attractiveness Rate)",
            "NPV and IRR"
        ]
    }
    
}