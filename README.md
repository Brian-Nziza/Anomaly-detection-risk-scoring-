Transaction Anomaly Detection

Brief overview

How can you tell when a transaction is unusual if you don’t have clear fraud labels?

Instead of predicting fraud directly, the system learns what normal transaction behavior looks like and then measures how much new transactions deviate from that behavior.

The output is not a yes/no decision.
It’s a risk score that shows how unexpected a transaction is.

Why I built this

When I started reading about fraud and transaction monitoring, one thing stood out quickly:
most real transaction data is unlabeled, delayed, or messy.

That makes pure classification approaches unrealistic.

So I wanted to understand how systems can:

learn patterns without labels

adapt to different user behavior

flag things that are worth looking at, not definitively bad

This project is my attempt to explore that idea in a practical way.

The basic idea

The system works by learning patterns from past transactions.

For example:

how much an account usually spends

how often transactions happen

how consistent the timing is

When a new transaction comes in, the system asks:

“Does this look similar to what I’ve seen before for this account?”

If it does, the risk stays low.
If it doesn’t, the risk increases.

That’s the entire logic.

Data used

The project uses public or synthetic transaction data.

Each transaction includes:

an amount

a timestamp

an account identifier

a merchant or category

There is no personal or sensitive information.

Feature design (the most important part)

Raw transaction values are not very useful on their own.

A €300 transaction might be:

completely normal for one account

very unusual for another

To handle this, transactions are converted into behavior-based features, such as:

amount relative to recent spending

time since the previous transaction

transaction frequency over short windows

This step took the most experimentation and had the biggest impact on results.

Learning normal behavior

The model is trained using unsupervised anomaly detection.

That means:

no fraud labels

no predefined rules

learning directly from historical behavior

The assumption is simple:

normal behavior happens often

unusual behavior is rare and harder to fit into patterns

The model learns that difference and assigns a score accordingly.

Anomaly scores vs risk scores

The model first produces an anomaly score.

Higher score → harder to explain using learned behavior.

To make this easier to interpret, anomaly scores are mapped to a 0–100 risk scale.

This avoids sharp thresholds and keeps uncertainty visible.

Project structure

The pipeline is intentionally simple:

Load transaction data

Generate behavioral features

Train the anomaly detection model

Score transactions

Save results for inspection

Each step is separated so it’s easy to follow and modify.

How to run the project

You only need Python.

1. Clone the repository
git clone https://github.com/your-username/transaction-anomaly-detection.git
cd transaction-anomaly-detection

2. (Optional) Create a virtual environment
python -m venv venv
source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Add data

Place a CSV file in the data/ folder.

Minimum required columns:

transaction amount

timestamp

account ID

Example:

data/transactions.csv

5. Train the model
python train_model.py


This trains the anomaly detection model using historical data.

6. Score transactions
python score_transactions.py


This generates anomaly and risk scores and saves them to outputs/.

Limitations

This is a learning project, not a production system.

Some things are simplified:

batch processing only

static training data

no live feedback loop

no regulatory constraints

These choices were intentional to keep the focus on behavior and learning.

What I would improve next

If I continued this project, I would:

add detection for behavior drift over time

experiment with per-user baselines

combine simple rules with model scores

move toward streaming data

What I learned

Working on this project helped me understand:

why unsupervised methods are common in finance

how much feature design matters

how systems can surface risk without pretending to be certain
