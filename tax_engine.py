# Crypto Tax Pro 2026 - Core Engine
# This runs automatically in the background

def calculate_taxes(transactions, country="Norway"):
    # Placeholder - replace with real calculation logic
    total_gain = sum(t.get('gain', 0) for t in transactions)
    tax_rate = 0.25 if country == "Norway" else 0.20
    tax_owed = total_gain * tax_rate
    
    return {
        "total_gain": round(total_gain, 2),
        "tax_owed": round(tax_owed, 2),
        "country": country,
        "optimized": True,
        "report_url": "https://cryptotax.pro/report/12345"
    }

print('Crypto Tax Pro 2026 - Ready for passive income')