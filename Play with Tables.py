#1. Import the attached database
#2. Import SQLite and connect the database with SQLite
#3. Print all the tables present inside the database
#4. Print the table Team and analyze its fields/columns
#5. Display full_name, nickname, city, year_founded of teams that have been founded after 1990
#6. Display all the details of teams that belong to the states - Texas and New York
#7. Check which teams out of all the teams have their names beginning with Los
#8. Check the names of the teams that have been found, the earliest and the latest (Hint - First, find the minimum and maximum value of year_founded, then get the names of the teams that have the same year_founded.

import sqlite3
# Connect to the database
conn = sqlite3.connect('basketball.sqlite')
# Create a cursor object to interact with the database
cursor = conn.cursor()
# Print all the tables present inside the database
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
print("Tables in the database:")
for table in tables:
    print(table[0])
# Print the table Team and analyze its fields/columns
cursor.execute("PRAGMA table_info(Team);")
columns = cursor.fetchall()
print("\nColumns in the Team table:")
for column in columns:
    print(column[1])
# Display full_name, nickname, city, year_founded of teams that have been founded after 1990    
cursor.execute("SELECT full_name, nickname, city, year_founded FROM Team WHERE year_founded > 1990;")
teams_after_1990 = cursor.fetchall()
print("\nTeams founded after 1990:")    
for team in teams_after_1990:
    print(team)
# Display all the details of teams that belong to the states - Texas and New York
cursor.execute("SELECT * FROM Team WHERE state IN ('Texas', 'New York');")
teams_texas_newyork = cursor.fetchall()
print("\nTeams from Texas and New York:")
for team in teams_texas_newyork:
    print(team)
# Check which teams out of all the teams have their names beginning with Los
cursor.execute("SELECT full_name FROM Team WHERE full_name LIKE 'Los%';")
teams_los = cursor.fetchall()
print("\nTeams with names beginning with 'Los':")
for team in teams_los:
    print(team[0])
# Check the names of the teams that have been found, the earliest and the latest
cursor.execute("SELECT MIN(year_founded), MAX(year_founded) FROM Team;")
min_year, max_year = cursor.fetchone()
print(f"\nEarliest year founded: {min_year}, Latest year founded: {max_year}")
cursor.execute("SELECT full_name FROM Team WHERE year_founded = ? OR year_founded = ?;", (min_year, max_year))
teams_earliest_latest = cursor.fetchall()
print("\nTeams founded in the earliest and latest years:")
for team in teams_earliest_latest:
    print(team[0])
# Close the connection
conn.close()