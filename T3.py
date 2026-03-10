def find_common(person_a, person_b) -> tuple[list | int]:
    set_person_a = set(person_a)
    set_person_b = set(person_b)
    hobbies = set_person_a & set_person_b
    return list(hobbies), len(hobbies)
    pass

person_a = ["coding", "hiking", "cooking", "surfing"]
person_b = ["hiking", "gaming", "coding"]

print(find_common(person_a, person_b))

def get_shared_interests(list1, list2) -> tuple:
    return list(sorted(set(list1) & set(list2))), len(set(list1) & set(list2))