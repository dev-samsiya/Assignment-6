
"""
dict_demo.py
Shows many dictionary operations: creation, access, update, nested dicts,
iteration, get(), setdefault(), pop(), and comprehension.
"""

def create_demo_dict():
    # Basic creation
    person = {
        'name': 'Alice',
        'age': 28,
        'skills': ['python', 'c++']
    }
    return person

def update_demo(person):
    # Add or update a key
    person['location'] = 'Chennai'      # assignment creates or updates
    person.update({'age': 29})          # update from another dict
    # Use setdefault to provide a default if missing
    person.setdefault('department', 'Engineering')
    return person

def access_and_iterate(person):
    # Safe access using get (doesn't raise KeyError)
    nickname = person.get('nickname', 'NoNick')
    # Iteration
    keys = list(person.keys())
    values = list(person.values())
    items = list(person.items())
    # Nested access
    first_skill = person['skills'][0] if person.get('skills') else None
    return {
        'nickname': nickname,
        'keys': keys,
        'values': values,
        'items': items,
        'first_skill': first_skill
    }

def pop_and_delete(person):
    # Remove and return a key
    removed = person.pop('department', None)  # None if not present
    # Delete with del (raises if missing)
    if 'nonexistent' in person:
        del person['nonexistent']
    return removed

def dict_comprehension_example():
    # create a dict mapping numbers to their squares
    squares = {n: n*n for n in range(1, 6)}
    return squares

if __name__ == '__main__':
    p = create_demo_dict()
    print('Original:', p)

    p = update_demo(p)
    print('After update:', p)

    info = access_and_iterate(p)
    print('Access & iterate:', info)

    removed = pop_and_delete(p)
    print('Popped department:', removed)
    print('After pop:', p)

    print('Comprehension (squares):', dict_comprehension_example())

