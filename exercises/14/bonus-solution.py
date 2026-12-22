# Bonus 14: check that the packages an AI app needs are installed, in new enough versions.
from importlib.metadata import PackageNotFoundError, version

from solution import allows, parse_requirement


def check_environment(requirements):
    for req in requirements:
        name, op, wanted = parse_requirement(req)
        try:
            have = version(name)
        except PackageNotFoundError:
            print(f"MISSING  {req}")
            continue
        numbers = ".".join(have.split(".")[:3])           # 2.5.5 from 2.5.5, ignore extra parts
        print(f"{'OK      ' if allows(op, wanted, numbers) else f'TOO OLD (have {have})'}  {req}")


if __name__ == "__main__":
    check_environment(["httpx>=0.28", "numpy>=2.0", "pytest>=99.0", "nothere>=1.0"])
