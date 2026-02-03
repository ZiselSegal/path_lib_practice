from pathlib import Path
#1

#A
def print_my_path():
    my_path = Path.cwd()
    current = my_path.name
    print(current)
# print_my_path()

#B and C
def create_file_path():
    my_path = Path.cwd()
    new_path = (my_path) / 'files' / 'data.txt'
    print(new_path)
# create_file_path()

#D
def print_home_path():
    home = Path.home()
    print(home)
# print_home_path()

#2
def check_if_file_exist():
    file_path = Path('data.txt')
    if file_path.exists():
        print('the file exists')
    else:
        file_path.write_text(f'{file_path} is a new file created by pathlib')
    with open(file_path,'r') as f:
        print(f.read())
# check_if_file_exist()

#3
def info_on_path():
    given_path = Path('documents/reports/annual_report.pdf')
    print(given_path.stem)
    print(given_path.name)
    print(given_path.suffix)
    print(given_path.parent.name)
    print(given_path.parent)
# info_on_path()
#no

#4
def files_list():
    my_path = Path.cwd()
    dirs = 0
    files = 0
    for item in my_path.iterdir():
        if item.is_dir():
            dirs += 1
            print(f'dir: {item.name}')
        else:
            files += 1
            print(f'file: {item.name}')
    print(f'number of dirs: {dirs}')
    print(f'number of files: {files}')     
# files_list()

#5
def file_search():
    my_folder = Path.cwd()
    py_files = list(my_folder.glob('*.py'))
    print(f'py files in dir: {len(py_files)}')
    for file in py_files:
        print(f'py file {file.name}')
    txt_files = list(my_folder.glob('*.txt'))
    print (f'txt files in dir: {len(txt_files)}')
    for file in txt_files:
        print(f'txt file {file.name}')
# file_search()
    

