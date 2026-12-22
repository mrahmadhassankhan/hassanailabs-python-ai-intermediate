class Base:
    def setup(self):
        print("Base.setup")


class Left(Base):
    def setup(self):
        print("Left.setup")
        super().setup()                       # the NEXT class in the MRO, not always Base


class Right(Base):
    def setup(self):
        print("Right.setup")
        super().setup()


class Both(Left, Right):                      # the diamond: Base is reached two ways
    def setup(self):
        print("Both.setup")
        super().setup()


Both().setup()                                # Base.setup runs only once
print([c.__name__ for c in Both.__mro__])
