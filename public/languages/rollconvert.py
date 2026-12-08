import json
import pprint
import copy

with open("src/utils/roll_types_old.json", "r") as f:
    roll_types = json.load(f)


result_lang = {}
result_roll = []
for table in roll_types:
    new_roll_types_entry = copy.deepcopy(table)
    new_lang_entry = {}
    def write(*path):
        source_cursor = table 
        dest_lang_cursor = new_lang_entry
        dest_roll_cursor = new_roll_types_entry

        for arg in path[:-1]:
            source_cursor = source_cursor[arg]
            dest_roll_cursor = dest_roll_cursor[arg]
            dest_lang_cursor = dest_lang_cursor.setdefault(str(arg), {})
        prefix = f"DS.rolls.{table['id']}."
        localize_entry = prefix + ".".join(str(x) for x in path)
        dest_lang_cursor[str(path[-1])] = source_cursor[path[-1]]
        dest_roll_cursor[path[-1]] = localize_entry


    write("label")
    write("tooltip")
    write("difficulty_tooltip")
    for k, v in table["results"].items():
        write("results", k, "label")
        write("results", k, "text")
        for index, penalty in enumerate(v.get("penalties", [])):
            write("results", k, "penalties", index, "label")
    result_lang[table["id"]] = new_lang_entry
    result_roll.append(new_roll_types_entry)
    # pprint.pprint(new_lang_entry, width=160)

# Post processing step, recursively crawl and turn array-like things back into arrays
def fixup(x):
    if isinstance(x, dict):
        if all(isinstance(y, int) for y in x.keys()):
            length = max(x.keys())
            return [x[i] for i in range(length + 1)]
        return {k: fixup(v) for k, v in x.items()}
    if isinstance(x, list):
        return [fixup(y) for y in x]
    return x
    

# result_roll = fixup(result_roll)
pprint.pprint(result_lang, width=160)
pprint.pprint(result_roll, width=160)

with open("src/utils/roll_types.json", "w") as f:
    json.dump(result_roll, f, indent=2)

with open("public/languages/en.json", "r") as f:
    en = json.load(f)

en["DS"]["rolls"] = result_lang
with open("public/languages/en.json", "w") as f:
    json.dump(en, f, indent=2)