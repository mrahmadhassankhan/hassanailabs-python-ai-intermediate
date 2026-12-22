from pydantic import ValidationError

from triage import Triage

replies = ['{"label": "billing", "confidence": 0.92}',
           '{"label": "refund", "confidence": 0.9}',
           '{"label": "billing", "confidence": 1.7}',
           'Sure! The label is billing.']
for reply in replies:
    try:
        print("ok: ", Triage.model_validate_json(reply))
    except ValidationError as e:
        print("bad:", e.errors()[0]["msg"][:60])
