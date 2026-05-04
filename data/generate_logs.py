import random
from datetime import datetime, timedelta
import os

#lista poziomu logow - info 4x bo statystycznie zkladam ze wiekosc logow to normalne zdarzenia
LOG_LEVELS = ["INFO", "INFO", "INFO", "INFO", "WARNING", "ERROR"]

#services - nazwa mikrosderwisow w systemie finansowym
#users - 99 usercs
SERVICES = ["payment-service", "auth-service", "transaction-api", "billing-service"]
USERS = [f"user_{i}" for i in range(1, 100)]

INFO_MESSAGES = [
    "Transaction processed successfully amount={amount} PLN user={user}",
    "User {user} logged in from IP {ip}",
    "Invoice {invoice_id} generated for user {user}",
    "Payment confirmation sent to {user}",
]
WARNING_MESSAGES = [
    "Slow database query detected duration={duration}ms query=SELECT_TRANSACTIONS",
    "Rate limit approaching for user {user} ({count} requests/min)",
    "Cache miss for key billing_user_{user}",
]
ERROR_MESSAGES = [
    "Failed to process payment for user {user}: insufficient_funds amount={amount}",
    "Database connection timeout after 30s service={service}",
    "Authentication failed for user {user}: invalid_token",
    "External API call failed: ProviderX returned 503",
    "Transaction rollback for user {user}: deadlock detected",
]

#funkcja tworzaca jedna linie logu - poziom serwis user, szablon do message i wypelnienie lsoowymi danymi
def generate_log_line(timestamp):
    level = random.choice(LOG_LEVELS)
    service = random.choice(SERVICES)
    user = random.choice(USERS)

    if level == "INFO":
        template = random.choice(INFO_MESSAGES)
    elif level == "WARNING":
        template = random.choice(WARNING_MESSAGES)
    else:
        template = random.choice(ERROR_MESSAGES)

    msg = template.format(
        amount=round(random.uniform(10, 5000), 2),
        user=user,
        ip=f"192.168.{random.randint(0,255)}.{random.randint(1,254)}",
        invoice_id=f"INV{random.randint(10000,99999)}",
        duration=random.randint(500, 5000),
        count=random.randint(50, 200),
        service=service,
    )

    return f"{timestamp.isoformat()} [{level}] {service} - {msg}"

#generuje 5000 logow z losowymi timestamps, sort chronologiczny
def main():
    os.makedirs("data", exist_ok=True)
    start = datetime(2025, 1, 1, 0, 0, 0)
    lines = []

    for i in range(5000):
        timestamp = start + timedelta(seconds=random.randint(0, 86400))
        lines.append(generate_log_line(timestamp))

    lines.sort()
#lacze liste w jeden tekst z liniami pomiedzy
    with open("data/sample_logs.log", "w") as f:
        f.write("\n".join(lines))

    print(f"Generated {len(lines)} log lines")

if __name__ == "__main__":
    main()