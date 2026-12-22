import json
import pickle


class Payload:
    def __reduce__(self):                                # pickle calls this to rebuild the object
        return (print, ("this code ran while loading the data!",))


data = pickle.dumps(Payload())                           # what an attacker could send you
pickle.loads(data)                                       # runs the attacker's code

reply = '{"label": "billing"}'                           # text from a model or a user
print(json.loads(reply))                                 # json only ever builds data
