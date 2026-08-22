"""Demonstrate key concepts from Chapter 10: Lists.

Run this script in VS Code to see examples of list operations,
mutability, aliasing, string/list conversions, and word list processing.
"""


def pop_first(lst: list[str]) -> object:
    """Remove and return the first element of a list.

    >>> pop_first(['a', 'b', 'c'])
    'a'
    """
    return lst.pop(0)


def make_word_list() -> list[str]:
    """Read words.txt and return a list of words.

    Usage:
        word_list = make_word_list()
    """
    word_list: list[str] = []
    for line in open('words.txt'):
        word = line.strip()
        word_list.append(word)
    return word_list


# NOTE: is_anagram, is_palindrome, reverse_sentence, and total_length below
# are complete solutions to Exercises 2-5 -- coach with hints, don't paste
# these in.

def is_anagram(word1: str, word2: str) -> bool:
    """Checks whether two words are anagrams.

    Sorts the letters of both words and compares the results.

    >>> is_anagram('tops', 'stop')
    True
    >>> is_anagram('skate', 'takes')
    True
    >>> is_anagram('tops', 'takes')
    False
    >>> is_anagram('skate', 'stop')
    False
    """
    return sorted(word1) == sorted(word2)


def is_palindrome(word: str) -> bool:
    """Check if a word is a palindrome.

    A palindrome reads the same forward and backward.

    >>> is_palindrome('bob')
    True
    >>> is_palindrome('alice')
    False
    >>> is_palindrome('a')
    True
    >>> is_palindrome('')
    True
    """
    return word == ''.join(reversed(word))


def reverse_sentence(input_string: str) -> str:
    """Reverse the words in a string and capitalize the first.

    >>> reverse_sentence('Reverse this sentence')
    'Sentence this reverse'
    >>> reverse_sentence('Python')
    'Python'
    >>> reverse_sentence('')
    ''
    >>> reverse_sentence('One for all and all for one')
    'One for all and all for one'
    """
    if not input_string:
        return ''
    words = input_string.split()[::-1]
    words[0] = words[0].capitalize()
    for i in range(1, len(words)):
        words[i] = words[i].lower()
    return ' '.join(words)


def total_length(str_list: list[str]) -> int:
    """Return the total length of all strings in a list.

    >>> total_length(['hello', 'world'])
    10
    >>> total_length([])
    0
    >>> total_length(['a', 'bb', 'ccc'])
    6
    """
    return sum(len(s) for s in str_list)


def reverse_word(word: str) -> str:
    """Return the reverse of a word.

    >>> reverse_word('parrot')
    'torrap'
    >>> reverse_word('noon')
    'noon'
    """
    return ''.join(reversed(word))


if __name__ == '__main__':
    print('=== Chapter 10: Lists Demo ===')

    # Basic list creation and operations
    print('\n--- List basics ---')
    cheeses = ['Cheddar', 'Edam', 'Gouda']
    print(f'cheeses = {cheeses}')
    print(f'len(cheeses) = {len(cheeses)}')
    print(f'cheeses[0] = {cheeses[0]}')

    # Mutability
    print('\n--- Mutability ---')
    numbers = [42, 123]
    numbers[1] = 17
    print(f'numbers after numbers[1] = 17: {numbers}')

    # List operations
    print('\n--- List operations ---')
    t1 = [1, 2]
    t2 = [3, 4]
    print(f'[1,2] + [3,4] = {t1 + t2}')
    print(f'["spam"] * 4 = {["spam"] * 4}')
    print(f'sum([1, 2]) = {sum(t1)}')

    # Methods
    print('\n--- List methods ---')
    letters = ['a', 'b', 'c', 'd']
    letters.append('e')
    print(f'After append("e"): {letters}')
    letters.extend(['f', 'g'])
    print(f'After extend(["f","g"]): {letters}')

    # Slices and copying
    print('\n--- Slices and copying ---')
    letters = ['a', 'b', 'c', 'd']
    print(f'letters[1:3] = {letters[1:3]}')
    print(f'letters[:] = {letters[:]}')
    print(f'list(letters) = {list(letters)}')

    # Aliasing vs equivalence
    print('\n--- Aliasing vs equivalence ---')
    a = [1, 2, 3]
    b = [1, 2, 3]
    c = a
    print(f'a = [1,2,3], b = [1,2,3], c = a')
    print(f'a is b: {a is b}  (equivalent but not identical)')
    print(f'a is c: {a is c}  (aliased — same object)')
    c[0] = 99
    print(f'After c[0] = 99, a = {a}  (a sees the change)')

    # String/list conversions
    print('\n--- String/list conversions ---')
    s = 'spam'
    t = list(s)
    print(f'list("spam") = {t}')
    s2 = 'pining for the fjords'
    words = s2.split()
    print(f'"pining for the fjords".split() = {words}')
    print(f'" ".join(words) = {" ".join(words)}')

    # Sorting
    print('\n--- Sorting ---')
    scramble = ['c', 'a', 'b']
    print(f'scramble = {scramble}')
    print(f'sorted(scramble) = {sorted(scramble)}')
    print(f'scramble after sorted = {scramble}  (unchanged)')
    print(f'sorted("letters") = {sorted("letters")}')
    print(f'"".join(sorted("letters")) = {"".join(sorted("letters"))}')

    # List arguments
    print('\n--- List arguments ---')
    letters = ['a', 'b', 'c']
    removed = pop_first(letters)
    print(f'pop_first([a,b,c]) returned: {removed}')
    print(f'letters after pop_first: {letters}')

    # Word list
    print('\n--- Word list ---')
    word_list = make_word_list()
    print(f'Word list has {len(word_list)} words')
    print(f'"demotic" in word_list: {"demotic" in word_list}')
    print(f'"contrafibularities" in word_list: {"contrafibularities" in word_list}')

    # Exercise: anagrams
    print('\n--- Anagram exercise ---')
    print(f'is_anagram("tops", "stop"): {is_anagram("tops", "stop")}')
    print(f'is_anagram("skate", "takes"): {is_anagram("skate", "takes")}')
    takes_anagrams: list[str] = []
    for w in word_list:
        if is_anagram(w, 'takes'):
            takes_anagrams.append(w)
    print(f'Anagrams of "takes": {takes_anagrams}')

    # Exercise: palindromes
    print('\n--- Palindrome exercise ---')
    print(f'is_palindrome("bob"): {is_palindrome("bob")}')
    print(f'is_palindrome("alice"): {is_palindrome("alice")}')
    long_palindromes: list[str] = []
    for w in word_list:
        if len(w) >= 7 and is_palindrome(w):
            long_palindromes.append(w)
    print(f'Palindromes with 7+ letters: {len(long_palindromes)} found')

    # Exercise: total length
    print('\n--- Total length exercise ---')
    total = total_length(word_list)
    print(f'Total length of all words: {total}')

    # Doctest
    print('\n--- Doctest ---')
    import doctest
    doctest.run_docstring_examples(is_anagram, globals())
    doctest.run_docstring_examples(is_palindrome, globals())
    doctest.run_docstring_examples(total_length, globals())
    doctest.run_docstring_examples(reverse_word, globals())
    print('All doctests passed.')
