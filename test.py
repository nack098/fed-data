import json
data = list()
with open("tmp/all_search_weapons.json") as file:
    data = json.load(file)

count = 0
new_data = list()
for i in data:
    if i["collection"] in ["tag_set_community_32", "tag_set_community_33", "tag_set_community_34", "tag_set_community_35"]:
        count += 1
        continue
    new_data.append(i)

print(count)
print(len(new_data))
