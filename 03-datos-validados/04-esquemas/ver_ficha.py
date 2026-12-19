import json

from buzon.parte import Ficha

print(json.dumps(Ficha.model_json_schema(), ensure_ascii=False, indent=2))
