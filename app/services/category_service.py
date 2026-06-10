"""
交易分類邏輯。

為了保持 MVP 可完成，這裡使用 keyword-based rule，不使用 ML。
好處：
- 可解釋
- 可測試
- 容易面試說明
"""

CATEGORY_RULES = {
    "Food": [
        "starbucks",
        "mcdonald",
        "restaurant",
        "cafe",
        "coffee",
        "food",
    ],
    "Transport": [
        "uber",
        "taxi",
        "metro",
        "mrt",
        "bus",
        "train",
    ],
    "Income": [
        "salary",
        "payroll",
        "bonus",
        "income",
    ],
    "Subscription": [
        "netflix",
        "spotify",
        "youtube",
        "subscription",
    ],
    "Shopping": [
        "apple",
        "amazon",
        "bookstore",
        "store",
        "shop",
    ],
}


def categorize_transaction(description: str) -> str:
    """
    根據 description 進行簡單分類。

    找到第一個符合的 keyword 就回傳對應 category。
    找不到就回傳 Uncategorized。
    """
    normalized = description.lower()

    for category, keywords in CATEGORY_RULES.items():
        for keyword in keywords:
            if keyword in normalized:
                return category

    return "Uncategorized"
