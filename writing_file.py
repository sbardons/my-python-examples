lines = ['Readme', 'How to write text files in Python']


with open('listfile.txt', 'w') as f:
    f.write('something \n'.join(lines))
    
    
more_lines = ['', 'Append text files', 'The End']
with open('listfile.txt', 'a') as f:
    f.writelines('\n'.join(more_lines))
    
    
import pprint
pprint.pprint({'avglen': 4.419354838709677, 
               'count:': 93,
               'mosts:': 'your',
               'longs:': ['stretched'],
               'shorts:': ['i', 'a'],})
               

#From HLIC pipeline - to automate
my dictionary = {'remove_index_w3':remove_Index, 'add_index_w3':addIndex,
                 'ninos_not_to_blank':blankninos_remove}
with open('adruk/HCLIC/manual.qa.txt', 'w') as f:
    print(my dictionary, file=f)
    f.close()