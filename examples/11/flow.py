def to_tokens(value):
    try:
        n = int(value)                         # may raise ValueError or TypeError
    except (ValueError, TypeError) as e:       # several types in one tuple
        print(f"  except: {type(e).__name__}")
        return None
    else:                                      # only when try raised nothing
        print("  else: parsed", n)
        return n
    finally:                                   # always, even after return
        print("  finally: done with", repr(value))


for v in ["256", "lots", None]:
    print(to_tokens(v))
