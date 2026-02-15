from pprint import pprint

def get_cats_info(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            cats = []
            for line in f:
                line = line.strip().split(',')
                if not line:
                    continue
                cat = {"id": line[0], "name": line[1], "age": line[2]}
                cats.append(cat)
            return cats
    except FileNotFoundError:
        print(f"File {path} not found.")
        return []
    except Exception as e:
        print(f"unexpected error: {e}")

pprint(get_cats_info("cats.txt"))