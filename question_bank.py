
# question_bank.py
# Each question: (question, options, correct_option_index)
# Option indexes start from 0.

QUESTION_BANK = {

    "DBMS": {
        "immediate": [
            ("What does DBMS stand for?", ["Data Backup Management System", "Database Management System", "Digital Base Management Software", "Data Building Management System"], 1),
            ("Which of the following is a database?", ["MS Word", "MySQL", "Paint", "Notepad"], 1),
            ("Which key uniquely identifies each row in a table?", ["Foreign key", "Candidate key", "Primary key", "Alternate key"], 2),
            ("Which SQL command retrieves data?", ["INSERT", "UPDATE", "SELECT", "DELETE"], 2),
            ("Which command removes a table from a database?", ["DROP", "SELECT", "UPDATE", "INSERT"], 0),
            ("What is a foreign key used for?", ["To encrypt data", "To link tables", "To delete records", "To sort rows"], 1),
            ("Which SQL clause filters rows?", ["ORDER BY", "GROUP BY", "WHERE", "JOIN"], 2),
            ("What does normalization help reduce?", ["Data redundancy", "Data security", "Data types", "Table names"], 0),
            ("Which relationship connects one row to many rows?", ["One-to-one", "One-to-many", "Many-to-one only", "None"], 1),
            ("Which SQL command adds a new row?", ["UPDATE", "ALTER", "INSERT", "DROP"], 2)
        ],
        "delayed": [
            ("Which software is an example of a relational DBMS?", ["MySQL", "PowerPoint", "Photoshop", "Windows Media Player"], 0),
            ("What is the main purpose of a primary key?", ["Allow duplicate rows", "Uniquely identify a record", "Store images only", "Sort a database"], 1),
            ("Which SQL statement displays all columns from Student?", ["GET ALL Student", "SELECT * FROM Student", "SHOW Student", "OPEN Student"], 1),
            ("Which SQL command changes existing records?", ["INSERT", "UPDATE", "CREATE", "DROP"], 1),
            ("A foreign key generally refers to which key in another table?", ["Primary key", "Temporary key", "Sorting key", "Null key"], 0),
            ("Which clause sorts query results?", ["WHERE", "HAVING", "ORDER BY", "VALUES"], 2),
            ("Which normal form removes repeating groups?", ["1NF", "2NF", "3NF", "BCNF only"], 0),
            ("What does a one-to-one relationship mean?", ["One record relates to one record", "One record relates to many records", "Many records relate to many records", "No records are related"], 0),
            ("Which command changes the structure of an existing table?", ["ALTER", "SELECT", "INSERT", "COMMIT"], 0),
            ("Which SQL command permanently removes selected rows based on a condition?", ["DELETE", "CREATE", "GRANT", "SELECT"], 0)
        ]
    },

    "Python": {
        "immediate": [
            ("Which symbol is used for comments in Python?", ["//", "#", "/*", "--"], 1),
            ("Which data type stores True or False?", ["int", "str", "bool", "list"], 2),
            ("Which function displays output?", ["input()", "print()", "display()", "write()"], 1),
            ("Which brackets are used to create a list?", ["{}", "()", "[]", "<>"], 2),
            ("What is the output of 3 ** 2?", ["6", "9", "8", "5"], 1),
            ("Which keyword defines a function?", ["function", "define", "def", "fun"], 2),
            ("Which method adds an item to the end of a list?", ["add()", "append()", "insertEnd()", "push()"], 1),
            ("Which loop is commonly used to iterate over a sequence?", ["for", "switch", "do", "repeat"], 0),
            ("What is the result of len('Python')?", ["5", "6", "7", "8"], 1),
            ("Which keyword is used to handle exceptions?", ["catch", "error", "try", "check"], 2)
        ],
        "delayed": [
            ("Which function accepts input from the keyboard?", ["scan()", "input()", "readline()", "get()"], 1),
            ("What is the type of the value 10.5?", ["int", "float", "str", "bool"], 1),
            ("Which collection stores key-value pairs?", ["Tuple", "Set", "Dictionary", "List"], 2),
            ("What is the output of 10 // 3?", ["3.33", "3", "1", "4"], 1),
            ("Which keyword returns a value from a function?", ["send", "yield only", "return", "break"], 2),
            ("Which list method removes and returns an item by position?", ["pop()", "clear()", "sort()", "copy()"], 0),
            ("Which statement skips the current loop iteration?", ["stop", "pass", "continue", "exit"], 2),
            ("What is the index of the first character in a Python string?", ["1", "-1", "0", "2"], 2),
            ("Which operator checks equality?", ["=", "==", "!=", "==="], 1),
            ("Which block runs when an exception is not raised in a try block?", ["except", "finally", "else", "raise"], 2)
        ]
    },

    "C Language": {
        "immediate": [
            ("Who developed the C programming language?", ["James Gosling", "Dennis Ritchie", "Bjarne Stroustrup", "Guido van Rossum"], 1),
            ("Which function is the usual starting point of a C program?", ["start()", "main()", "begin()", "run()"], 1),
            ("Which header is commonly used for printf()?", ["stdlib.h", "string.h", "stdio.h", "math.h"], 2),
            ("Which symbol ends most C statements?", [".", ":", ";", ","], 2),
            ("Which format specifier is used for an integer?", ["%f", "%c", "%d", "%s"], 2),
            ("Which operator obtains the address of a variable?", ["*", "&", "%", "#"], 1),
            ("Which loop checks its condition before executing the body?", ["do-while", "while", "Both always execute once", "None"], 1),
            ("Which data type stores a single character?", ["int", "float", "char", "double"], 2),
            ("Which keyword declares a constant variable?", ["fixed", "const", "constant", "final"], 1),
            ("Which statement exits a loop immediately?", ["skip", "continue", "break", "return only"], 2)
        ],
        "delayed": [
            ("Which language is widely considered a predecessor to C?", ["B", "Java", "Python", "C++"], 0),
            ("Which function is used to read formatted input in C?", ["printf()", "scanf()", "puts()", "write()"], 1),
            ("Which header provides the strlen() function?", ["stdio.h", "math.h", "string.h", "ctype.h"], 2),
            ("What is the result of 7 % 3 in C?", ["1", "2", "2.33", "0"], 0),
            ("Which operator accesses the value stored at a pointer address?", ["&", "*", "->", "."], 1),
            ("Which loop executes its body at least once?", ["for", "while", "do-while", "nested for"], 2),
            ("Which type is generally used to store a decimal value with single precision?", ["char", "int", "float", "void"], 2),
            ("What is the correct array index of the first element?", ["1", "0", "-1", "Depends on compiler"], 1),
            ("Which keyword sends a value back from a function?", ["break", "return", "continue", "goto"], 1),
            ("Which function allocates memory dynamically in C?", ["printf()", "malloc()", "strlen()", "fopen()"], 1)
        ]
    },

    "C++": {
        "immediate": [
            ("C++ is primarily known as which type of language?", ["Markup language", "Object-oriented programming language", "Database language", "Assembly language"], 1),
            ("Who developed C++?", ["Dennis Ritchie", "James Gosling", "Bjarne Stroustrup", "Ken Thompson"], 2),
            ("Which operator is used with cout for output?", ["<<", ">>", "->", "::"], 0),
            ("Which keyword creates a class?", ["object", "structonly", "class", "define"], 2),
            ("Which concept allows one class to acquire another class's features?", ["Encapsulation", "Inheritance", "Compilation", "Casting"], 1),
            ("Which access specifier makes members accessible only within the class?", ["public", "protected", "private", "global"], 2),
            ("Which symbol is used for the scope resolution operator?", [".", "::", "->", ":"], 1),
            ("Which function has the same name as its class?", ["Destructor", "Constructor", "Main function", "Friend function"], 1),
            ("Which feature allows the same function name with different parameters?", ["Overloading", "Overriding only", "Hiding", "Casting"], 0),
            ("Which stream is commonly used for keyboard input?", ["cout", "cerr", "cin", "clog"], 2)
        ],
        "delayed": [
            ("Which language was extended to create C++?", ["C", "Java", "Python", "Pascal"], 0),
            ("Which header is commonly used for cin and cout?", ["<stdio.h>", "<iostream>", "<string.h>", "<math.h>"], 1),
            ("What is an instance of a class called?", ["Function", "Object", "Operator", "Header"], 1),
            ("Which OOP concept bundles data and methods together?", ["Inheritance", "Encapsulation", "Recursion", "Iteration"], 1),
            ("Which access specifier allows access from derived classes but restricts general outside access?", ["private", "protected", "public", "static"], 1),
            ("What is the purpose of a destructor?", ["Initialize an object", "Destroy or clean up an object", "Overload an operator", "Create a namespace"], 1),
            ("Which operator is used to access a member through an object pointer?", ["::", ".", "->", "&"], 2),
            ("Which feature allows a derived class to provide its own version of a base-class virtual function?", ["Function overriding", "Function overloading", "Data hiding", "Templates"], 0),
            ("Which keyword can be used to define a constant member function?", ["const", "fixed", "static", "finalize"], 0),
            ("Which feature allows writing code that works with different data types?", ["Templates", "Destructors", "Namespaces", "Comments"], 0)
        ]
    },

    "Java": {
        "immediate": [
            ("Java was originally developed by which company?", ["Microsoft", "Sun Microsystems", "IBM", "Apple"], 1),
            ("Which method is the entry point of a standard Java application?", ["start()", "run()", "main()", "init()"], 2),
            ("Which keyword creates an object in Java?", ["class", "new", "this", "void"], 1),
            ("Which data type stores true or false?", ["int", "char", "boolean", "float"], 2),
            ("Which keyword is used to inherit a class?", ["implements", "extends", "inherits", "superclass"], 1),
            ("Which keyword prevents a class from being inherited?", ["static", "private", "final", "protected"], 2),
            ("Which package is automatically imported in Java?", ["java.util", "java.io", "java.lang", "java.net"], 2),
            ("Which loop is suitable when the number of iterations is known?", ["for", "while only", "switch", "if"], 0),
            ("Which keyword refers to the current object?", ["super", "this", "self", "current"], 1),
            ("Which block handles an exception?", ["try", "catch", "throw", "final"], 1)
        ],
        "delayed": [
            ("What is the compiled form of Java source code called?", ["Machine file", "Bytecode", "HTML", "Assembly only"], 1),
            ("Which component executes Java bytecode?", ["JVM", "JDK installer only", "Text editor", "Compiler only"], 0),
            ("Which keyword is used to implement an interface?", ["extends", "implements", "interface", "import"], 1),
            ("Which method compares the contents of Java strings?", ["==", "compare", "equals()", "same()"], 2),
            ("Which collection does not allow duplicate elements?", ["ArrayList", "HashSet", "LinkedList", "Vector"], 1),
            ("Which keyword calls a parent-class constructor?", ["this", "parent", "super", "base"], 2),
            ("Which keyword declares a class-level variable shared by instances?", ["static", "volatile", "transient", "native"], 0),
            ("Which access modifier provides the widest visibility?", ["private", "protected", "public", "default"], 2),
            ("Which exception category must generally be caught or declared?", ["Checked exception", "All runtime exceptions", "Errors only", "No exceptions"], 0),
            ("Which Java feature allows the same method name with different parameter lists?", ["Method overloading", "Method hiding", "Inheritance", "Abstraction"], 0)
        ]
    },

    "AIML": {
        "immediate": [
            ("What does AI stand for?", ["Automated Internet", "Artificial Intelligence", "Advanced Interface", "Applied Information"], 1),
            ("What does ML stand for?", ["Machine Learning", "Manual Logic", "Model Language", "Multiple Learning"], 0),
            ("Which is an example of supervised learning?", ["Clustering without labels", "Learning from labeled examples", "Random guessing", "Data compression"], 1),
            ("What is a dataset?", ["A collection of data", "A programming language", "A computer part", "A network cable"], 0),
            ("Which task predicts a category such as spam or not spam?", ["Classification", "Sorting files", "Encryption", "Rendering"], 0),
            ("Which task groups similar data points without given labels?", ["Regression", "Classification", "Clustering", "Translation"], 2),
            ("What is the purpose of training data?", ["To train a model", "To shut down a model", "To format a computer", "To store passwords only"], 0),
            ("Which is an example of an AI application?", ["Image recognition", "A plain calculator only", "A keyboard", "A USB cable"], 0),
            ("What does NLP stand for?", ["Natural Language Processing", "Network Learning Protocol", "Numeric Logic Program", "New Language Platform"], 0),
            ("What is overfitting?", ["Model performs well on training data but poorly on new data", "Model has no parameters", "Data is always missing", "Model never trains"], 0)
        ],
        "delayed": [
            ("Which field focuses on enabling computers to perform tasks requiring human-like intelligence?", ["AI", "Networking", "Accounting", "Operating systems"], 0),
            ("In machine learning, what is a feature?", ["An input variable used by a model", "The final computer screen", "A type of cable", "A password"], 0),
            ("Which learning approach uses examples with known target labels?", ["Unsupervised learning", "Supervised learning", "Reinforcement learning only", "Random learning"], 1),
            ("Predicting the price of a house is usually which task?", ["Classification", "Regression", "Clustering", "Tokenization"], 1),
            ("Which algorithm is commonly used for clustering?", ["K-means", "Linear regression", "Decision stump only", "Naive sorting"], 0),
            ("Why is test data used?", ["To evaluate performance on unseen examples", "To train the model repeatedly", "To delete features", "To label the training set"], 0),
            ("Which AI area helps computers understand human language?", ["NLP", "Computer graphics", "Database indexing", "Operating systems"], 0),
            ("What is a neural network inspired by?", ["The human brain", "A filing cabinet", "A database table", "A printer"], 0),
            ("What is underfitting?", ["Model is too simple to learn patterns well", "Model memorizes training examples", "Model has perfect accuracy", "Model has too much data"], 0),
            ("In reinforcement learning, an agent learns mainly through what?", ["Rewards and penalties", "Only labeled spreadsheets", "Manual sorting", "Static web pages"], 0)
        ]
    }
}
