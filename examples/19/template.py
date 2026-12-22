from string import Template

PROMPT = Template("Summarise for $audience in $n bullet points:\n\n$text")
print(PROMPT.substitute(audience="a student", n=3, text="HTTP is ..."))

try:
    PROMPT.substitute(audience="a student")
except KeyError as e:
    print("missing:", e)
print(PROMPT.safe_substitute(audience="a student").splitlines()[0])   # leaves the missing ones as they are

code = 'Explain: {"a": 1}  (with $$5 budget)'                          # $$ is a literal $
print(Template(code).substitute())
