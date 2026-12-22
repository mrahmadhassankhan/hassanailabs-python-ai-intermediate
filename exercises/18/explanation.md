# Exercise 18 explained

Models are asked for JSON but often add "Sure! Here it is:" and wrap it in code fences. A regex with `re.DOTALL` (so `.`
crosses newlines) and a lazy `.*?` (so it stops at the first closing fence, not the last) finds the block. If there is
no fence, the greedy `\{.*\}` takes the outermost braces. `json.loads` then decides if it is really JSON; a regex
cannot check nesting, so let the parser do that part.

Named groups make a pattern read like the data it matches, and `m.group("tokens")` does not break when you add a group
in front. Searching each field separately makes the order irrelevant, which keeps the pattern simple.

`re.sub` with a function computes each replacement from the match, which is how you keep part of a secret (the first
letter, the domain) and hide the rest. Lookbehind `(?<=\$)` and `(?<=[.!?])` check what comes before without making it
part of the match, so the `$` is not in the number and the `.` stays with its sentence.

Another way to extract JSON: ask the model for JSON with `responseMimeType` and a `responseSchema` (lesson 20). Keep
the regex as the fallback for models and replies you do not control.
