# Slang-Gang: Campus Slang Dictionary

A command-line Python dictionary for campus and hostel slang. Search meanings,
add your own terms, edit or delete entries, and view everything. Entries are
saved to a JSON file. Built for the Campus Slang Dictionary task of the Ascent
Labs Python Programming Internship.

## Features
- Search for a term (case-insensitive) with "Did you mean...?" suggestions
- Add, edit and delete slang entries
- Show all terms in alphabetical order
- Saves everything to `slang.json`, so entries stay after the program closes
- Input validation for empty terms, empty meanings and duplicates

## Reflection

**What I built:** A slang dictionary that runs in the terminal. Terms and
meanings are stored as key-value pairs in a dictionary, and the user can
search, add, edit, delete and list them. I filled it with my own set of
current slang and hostel terms, and added a JSON file so the data is saved.

**What broke:** The new slang I added or edited was not being kept, because it
only lived in memory while the program ran. I fixed this by creating a JSON
file (`slang.json`) that the program saves to after every change and loads from
at startup.

**What I'd change:** I'd add fuzzy matching so a typo like "rizzz" still finds
"rizz". I'd let each term have more than one meaning or an example sentence. I'd
add an export and import option so friends can share their slang lists, and add
tests for the functions.
