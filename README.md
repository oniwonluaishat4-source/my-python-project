# my-python-project

coverting number 1-20 in to words
def number_to_word(n):
    words = {
        1: 'one',
        2: 'two',
        3: 'three',
        4: 'four',
        5: 'five',
        6: 'six',
        7: 'seven',
        8: 'eight',
        9: 'nine',
        10: 'ten',
        11: 'eleven',
        12: 'twelve',
        13: 'thirteen',
        14: 'fourteen',
        15: 'fifteen',
        16: 'sixteen',
        17: 'seventeen',
        18: 'eighteen',
        19: 'nineteen',
        20: 'twenty'
    }
    return words.get(n, 'number out of range')

if __name__ == '__main__':
    try:
        value = int(input('Enter a number from 1 to 20: '))
    except ValueError:
        print('Invalid input')
    else:
        print(number_to_word(value))
