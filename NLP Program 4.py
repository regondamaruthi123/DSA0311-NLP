def pluralize(word):
    # Rule transitions: (Suffix, Replacement)
    rules = [
        (('s', 'x', 'z', 'ch', 'sh'), 'es'),
        (('f',), 'ves'), # Simplified (leaf -> leaves)
        (('fe',), 'ves') # Simplified (knife -> knives)
    ]

    # Handle 'y' specifically (consonant + y -> ies)
    if word.endswith('y') and word[-2] not in 'aeiou':
        return word[:-1] + 'ies'

    # Apply standard rules
    for suffix, replacement in rules:
        if word.endswith(suffix):
            # Special case for 'f'/'fe'
            if replacement == 'ves':
                return word.rsplit('f', 1)[0] + 'ves'
            return word + replacement

    return word + 's'

# Quick Test
print([pluralize(w) for w in ["dog", "wish", "city", "leaf"]])
# Output: ['dogs', 'wishes', 'cities', 'leaves']
