import sqlite3

def connectDB():
    return sqlite3.connect('movies.db')

def getColumnList():
    db = connectDB()
    cursor = db.cursor()
    cursor.execute('PRAGMA table_info(movies)')
    columns = cursor.fetchall()
    db.close()
    return [column[1] for column in columns]

def returnAllMovies():
    db = connectDB()
    cursor = db.cursor()
    cursor.execute('SELECT * FROM movies')
    movies = cursor.fetchall()    
    db.close()
    return movies

def findMovieFullText(keyword):
    movies = returnAllMovies()
    foundMovies = []
    for row in movies:
        for column in row:
            if keyword.lower() in str(column).lower():
                foundMovies.append(row)
                break
    return foundMovies

def returnFilteredMovies(columnName, keyword):
    db = connectDB()
    cursor = db.cursor()
    cursor.execute('SELECT * FROM movies WHERE ' + columnName + ' LIKE ?', ('%' + keyword + '%',))
    movies = cursor.fetchall()    
    db.close()
    return movies

def findMovieFiltered(columnName, keyword):
    movies = returnFilteredMovies(columnName, keyword)
    foundMovies = []
    for row in movies:
        if keyword.lower() in str(row[getColumnList().index(columnName)]).lower():
            foundMovies.append(row)
    return foundMovies

def printMovies(movies):
    print('Found {0} movies matching your criteria'.format(len(movies)))
    for row in movies:
        print('{0} {1}'.format(row[1], row[2]))

def searchMovies():
    option = input(
    '''Enter search option:  
1) all (A) 
2) filtered (F)
''')

    if option.lower() == 'all' or option.lower() == 'a' or option == '1':
        keyword = input('Enter keyword: ')
        printMovies(findMovieFullText(keyword))
    elif option.lower() == 'filtered' or option.lower() == 'f' or option == '2':
        columnList = getColumnList()
        columnName = input('Enter column name to filter by ({0}): '.format(', '.join(columnList)))
        if columnName not in columnList:
            print('Invalid column name')
            exit()
        keyword = input('Enter keyword: ')
        printMovies(findMovieFiltered(columnName, keyword))

searchMovies()
