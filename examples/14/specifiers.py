from packaging.specifiers import SpecifierSet

versions = ["0.27.0", "0.28.0", "0.28.1", "0.29.0", "1.0.0"]
for spec in ["==0.28.1", ">=0.28", "~=0.28.0", "~=0.28", ">=0.28,<1"]:
    ok = [v for v in versions if v in SpecifierSet(spec)]       # which versions the rule allows
    print(f"{spec:10} -> {ok}")
