from memory_extractor import *

memory = extract_memory('I\'m learning Newton\'s law.', 'it is my class 10 physics syllabus.')

print('Extracted Memory:')
print(memory)

memory = extract_memory('What is the current time?', '10 pm is current time')

print('Extracted Memory:')
print(memory)
