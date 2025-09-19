from git import Repo, Actor
from ascii_bitmap import ASCII_CHARS
from datetime import datetime, timezone


input_message = input("Enter message for chart:").upper()
message_2d = []
length = 0
for char in input_message:
    if char in ASCII_CHARS:
        message_2d.append(ASCII_CHARS[char])
    else:
        message_2d.append(ASCII_CHARS[' '])

matrix = [[] for i in range(7)]
for char in message_2d:
    for i in range(len(char)):
        matrix[i].extend(char[i] + [0])

print(message_2d)
if len(matrix[0]) > 52:
    print("Maximum length is is 10 characters!")
    exit()

year = int(input("Enter year for git history:"))

repo = None
try: 
    repo = Repo('./sample_repo')
except Exception:
    repo = Repo.init('./sample_repo')

start_day = (datetime(year, 1, 1).weekday()+1)%7 


for i in range(7-start_day, 358, 1): #evenly divisible
    #want the map to be indexed the same as a regular matrix
    #so i // 7 is the column
    #i % 7 is the row 

    col = (i-(7-start_day)) // 7 
    row = (i-(7-start_day)) % 7 

    try:
        if col < len(matrix[0]) and matrix[row][col] == 1:
            date = datetime.strptime(f'{year}-{i+1}', '%Y-%j').replace(tzinfo=timezone.utc)
            repo.index.commit("Day"+str(i+1), author=Actor("Lucas Omstead", "lucasomstead@gmail.com"), author_date=date, commit_date=date)
            print("ADDED COMMIT DAY", col*7+row)
    except Exception as e:
        print(col, row, "error")
        raise

#so if 0 0 is a commit and the year started on monday
#we want it to only start on the following week
#you want it to act like sunday is the first day


# Pretty print the matrix
def pretty_print_matrix(matrix):
    print("\nGenerated matrix pattern:")
    print("=" * (len(matrix[0]) * 2 + 1))
    for row in matrix:
        print("|" + "".join(str(cell) for cell in row) + "|")
    print("=" * (len(matrix[0]) * 2 + 1))

pretty_print_matrix(matrix)

print(f"Created commits for {input_message} in ./sample_repo for year {year}")

