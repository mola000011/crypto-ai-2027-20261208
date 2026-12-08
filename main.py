"""Bot Flow Is the Market: one bold crypto-and-AI line for 2027."""

import os

PREDICTION = (
    "By late 2027, AI agents will sign more on-chain transactions than "
    "humans, and the biggest DEX will report bot flow as its primary market."
)
# The call: agent-signed flow stops being a footnote and becomes the market
# that the largest venue reports first, ahead of human order flow.


def emit_prediction():
    assert 1 <= len(PREDICTION) <= 200
    assert "\n" not in PREDICTION
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PREDICTION)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        assert handle.read() == PREDICTION


if __name__ == "__main__":
    emit_prediction()
