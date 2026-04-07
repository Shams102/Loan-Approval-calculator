import numpy as np
import pandas as pd

def generate_dataset(n_samples=2000):
    np.random.seed(42)

    income = np.random.randint(20000, 100000, n_samples)
    credit_score = np.random.randint(300, 850, n_samples)
    age = np.random.randint(18, 60, n_samples)
    loan_amount = np.random.randint(5000, 50000, n_samples)
    employment_status = np.random.randint(0, 2, n_samples)

    # dependency
    credit_score = credit_score + (employment_status * 20)

    # complex logic
    approved = (
        (credit_score > 650) |
        ((income > 50000) & (loan_amount < 25000)) |
        ((employment_status == 1) & (credit_score > 580) & (loan_amount < 20000)) |
        (income > 80000)
    ).astype(int)

    # noise
    noise_idx = np.random.choice(n_samples, int(0.15 * n_samples), replace=False)
    approved[noise_idx] = 1 - approved[noise_idx]

    df = pd.DataFrame({
        "income": income,
        "credit_score": credit_score,
        "age": age,
        "loan_amount": loan_amount,
        "employment_status": employment_status,
        "approved": approved
    })

    return df

df = generate_dataset()
df.to_csv("loan_data.csv", index=False)

print("✅ loan_data.csv created")