def call_all(prompts):
    errors, results = [], []
    for p in prompts:
        try:
            if "slow" in p:
                raise TimeoutError(f"{p!r} took too long")
            if "secret" in p:
                raise PermissionError(f"{p!r} was blocked")
            results.append(p.upper())
        except Exception as e:
            errors.append(e)
    if errors:
        raise ExceptionGroup("some prompts failed", errors)   # several errors at once
    return results


try:
    call_all(["hi", "slow one", "secret plan", "another slow"])
except* TimeoutError as group:                                # handles only the timeouts
    print("retry later:", [str(e) for e in group.exceptions])
except* PermissionError as group:                             # and, separately, the blocked ones
    print("never retry:", [str(e) for e in group.exceptions])
