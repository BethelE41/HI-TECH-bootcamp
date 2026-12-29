# treasure map
row1=["🎅🏼", "🎅🏼", "🎅🏼"]
row2=["🎅🏼", "🎅🏼", "🎅🏼"]
row3=["🎅🏼", "🎅🏼", "🎅🏼"]
map=[row1, row2, row3]
print(f'{row1}\n{row2}\n{row3}')
place=input("Where you want to put the treasure?")
column=int(place[0])
row=int(place[1])
# selected_row=map[column-1]
# selected_row[row - 1]="X"
map[column-1][row-1]="X"
print(f'{row1}\n{row2}\n{row3}')