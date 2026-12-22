# Exercise 33 hints

1. `load_tickets`: `pd.read_csv(path, dtype=str).fillna("")`, then `df["text"] = df["text"].str.strip()`, then
   `df[df["text"] != ""].drop_duplicates("id")`, then `.sort_values("id").reset_index(drop=True)`.
2. `parse_triage`: `try: return Triage.model_validate_json(reply)` and `except ValidationError: return None`.
3. `classify`: `r = client.post(f"/v1beta/models/{model}:generateContent", json=body)`, `r.raise_for_status()`, then the
   text is `r.json()["candidates"][0]["content"]["parts"][0]["text"]`.
4. `save`: the `?` placeholders, `int(conf < 0.5)` for needs_review, and `db.commit()`. `report`: lesson 26's
   `groupby(...).agg(name=("column", "function"))`, then `sort_values("tickets", ascending=False)`.
