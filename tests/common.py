from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BRANCH_FLOW = (
    'INIT "Alice Kim"', 'COMMIT "Initial commit"', 'BRANCH feature',
    'SWITCH feature', 'COMMIT "Login login"', 'SWITCH main', 'COMMIT "Payment feature"',
)


def log_ids(output):
    return [line.split()[1] for line in output.splitlines() if line.startswith('commit ')]
