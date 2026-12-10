
LEARNING_CONTENT = {

    "DBMS": {
        "title": "Database Management System",

        "intro": """
        A Database Management System (DBMS) is a software system used
        to create, store, organize, retrieve and manage data efficiently.
        It provides an interface between users, applications and the
        database. A database stores related information in an organized
        manner so that users can access and modify it whenever required.

        In traditional file-based systems, information is stored in
        separate files. This can lead to data duplication, inconsistency,
        difficulty in accessing information and security problems.
        DBMS overcomes many of these limitations by providing a
        systematic way to manage data.

        DBMS is an important part of modern information systems.
        Banks use it to manage customer accounts and transactions.
        Colleges use it to maintain student records and examination
        details. Hospitals use it to store patient information, while
        online shopping platforms use it to manage products, orders
        and customer details.

        A DBMS supports multiple users, provides security, maintains
        data integrity and helps perform database operations efficiently.
        Popular database management systems include MySQL, Oracle,
        PostgreSQL, Microsoft SQL Server and SQLite.
        """,

        "points": [
            "1. Database: A database is an organized collection of logically related information. It allows data to be stored systematically so that it can be searched, retrieved and updated. For example, a college database may contain student details, faculty records, courses, attendance and examination results.",

            "2. DBMS: A DBMS is software that allows users to interact with a database. It provides facilities for inserting, updating, deleting and retrieving records. It also manages security, backup, recovery and concurrent access.",

            "3. File System vs DBMS: A traditional file system stores information in separate files, whereas a DBMS provides centralized and structured data management. A DBMS helps reduce unnecessary duplication, improve consistency and simplify data retrieval.",

            "4. Data Models: A data model describes how information is organized in a database. Common models include hierarchical, network, relational and object-oriented models. The relational model stores information in tables connected through relationships.",

            "5. Relational Database: A relational database stores information in tables. Each table consists of rows and columns. Rows represent individual records, while columns represent attributes such as name, USN, age and department.",

            "6. Primary Key: A primary key is an attribute or combination of attributes that uniquely identifies each record in a table. It cannot contain duplicate values or NULL values. For example, a student's USN can act as the primary key.",

            "7. Foreign Key: A foreign key is an attribute in one table that refers to a primary key or candidate key in another table. It establishes relationships between tables and helps maintain referential integrity.",

            "8. Candidate Key and Super Key: A super key is any set of attributes that uniquely identifies a record. A candidate key is a minimal super key, meaning no unnecessary attribute is included. One candidate key is selected as the primary key.",

            "9. SQL: Structured Query Language is used to communicate with relational databases. It supports operations such as creating tables, inserting records, retrieving information, modifying values and deleting data.",

            "10. SQL Commands: SQL commands are commonly divided into DDL, DML, DQL, DCL and TCL. CREATE and ALTER belong to DDL. INSERT, UPDATE and DELETE belong to DML. SELECT is used for querying. GRANT and REVOKE are DCL commands, while COMMIT and ROLLBACK are TCL commands.",

            "11. Constraints: Constraints are rules applied to table columns to maintain data accuracy. Common constraints include NOT NULL, UNIQUE, PRIMARY KEY, FOREIGN KEY, CHECK and DEFAULT.",

            "12. Normalization: Normalization is the process of organizing data into appropriate tables to reduce redundancy and avoid modification anomalies. It improves consistency and makes database maintenance easier.",

            "13. First Normal Form: A table is in First Normal Form (1NF) when each column contains atomic values and there are no repeating groups. Each field should contain a single value rather than a list of values.",

            "14. Second Normal Form: A table is in Second Normal Form (2NF) when it is already in 1NF and every non-key attribute depends on the whole candidate key, not just part of a composite key.",

            "15. Third Normal Form: A table is in Third Normal Form (3NF) when it is in 2NF and non-key attributes do not have inappropriate transitive dependencies on a candidate key.",

            "16. Transactions: A transaction is a group of database operations treated as a single logical unit. For example, transferring money between two bank accounts requires one account to be debited and another to be credited.",

            "17. ACID Properties: Atomicity ensures all operations in a transaction succeed or none do. Consistency maintains database rules. Isolation controls interference between concurrent transactions. Durability ensures committed changes are preserved.",

            "18. Indexing: An index is a data structure that helps a database locate records more quickly. It improves search performance, although indexes require additional storage and may slow down some insert and update operations.",

            "19. Joins: Joins combine related records from multiple tables. Common types include INNER JOIN, LEFT JOIN, RIGHT JOIN and FULL OUTER JOIN. They are useful when information is distributed across related tables.",

            "20. Concurrency Control: Concurrency control manages simultaneous transactions so that database consistency is maintained. Techniques such as locking and timestamp ordering help avoid conflicts.",

            "21. Backup and Recovery: Backup creates copies of database information for protection. Recovery techniques help restore data after system failures, accidental deletion or hardware problems.",

            "22. Database Security: DBMS provides authentication, authorization and access control. These features help ensure that only permitted users can view or modify sensitive information."
        ],

        "example": """
        EXAMPLE 1: COLLEGE DATABASE

        Consider a college that maintains information about students.

        STUDENT TABLE

        USN       NAME       DEPARTMENT
        101       Rahul      CSE
        102       Priya      ECE
        103       Anil       ISE

        Here, USN uniquely identifies every student and can be used
        as the primary key.

        SQL QUERY:
        SELECT * FROM STUDENT;

        This query retrieves all records from the STUDENT table.

        EXAMPLE 2: BANK TRANSACTION

        Suppose a customer transfers Rs. 500 from Account A to
        Account B.

        1. Rs. 500 is deducted from Account A.
        2. Rs. 500 is added to Account B.
        3. Both operations must succeed together.

        If the second operation fails, the first operation should
        be rolled back. This demonstrates transaction atomicity.

        EXAMPLE 3: TABLE RELATIONSHIP

        A STUDENT table contains USN and Name.
        A MARKS table contains USN and Marks.

        USN connects both tables. A foreign key in MARKS can refer
        to the student's USN in STUDENT.
        """,

        "cards": [
            {"question": "What is DBMS?", "answer": "Software used to create, store, organize and manage databases."},
            {"question": "Who is known for developing the relational model?", "answer": "Edgar F. Codd."},
            {"question": "What is a primary key?", "answer": "An attribute that uniquely identifies a record."},
            {"question": "What is a foreign key?", "answer": "An attribute that refers to a key in another or the same table."},
            {"question": "What does SQL stand for?", "answer": "Structured Query Language."},
            {"question": "What is normalization?", "answer": "Organizing tables to reduce redundancy and modification anomalies."},
            {"question": "What is 1NF?", "answer": "A normal form requiring atomic values and no repeating groups."},
            {"question": "What is a transaction?", "answer": "A group of database operations treated as one logical unit."},
            {"question": "What does ACID stand for?", "answer": "Atomicity, Consistency, Isolation and Durability."},
            {"question": "What is indexing?", "answer": "A technique used to speed up data retrieval."},
            {"question": "What is an INNER JOIN?", "answer": "It returns matching records from both joined tables."},
            {"question": "What does COMMIT do?", "answer": "It permanently saves the changes made by a transaction."}
        ],

        "challenge": "Which ACID property ensures that a transaction is completed entirely or not at all?",
        "answer": "Atomicity"
    },


    "Python": {
        "title": "Python Programming",

        "intro": """
        Python is a high-level, interpreted, general-purpose programming
        language known for its simple syntax and readability. It was
        developed by Guido van Rossum and was first released in 1991.

        Python was designed to make programming easier to understand
        and write. Its syntax resembles ordinary English, allowing
        beginners to concentrate on problem-solving instead of complex
        language rules.

        Python supports procedural, object-oriented and functional
        programming. It provides a large standard library and thousands
        of external packages that extend its capabilities.

        Python is widely used in web development, artificial
        intelligence, machine learning, data analysis, automation,
        cybersecurity, scientific computing and application development.

        Popular frameworks and libraries include Flask, Django,
        NumPy, Pandas, Matplotlib, TensorFlow and Scikit-learn.
        """,

        "points": [
            "1. Features of Python: Python is easy to read, dynamically typed, interpreted and portable. It supports multiple programming paradigms and has a large collection of libraries.",

            "2. Variables: A variable is a name that refers to a value stored during program execution. Python does not require explicit declaration of variable types.",

            "3. Data Types: Python provides numeric types such as int and float, text type str, Boolean type bool and collection types such as list, tuple, set and dict.",

            "4. Type Conversion: Type conversion changes a value from one data type to another. Functions such as int(), float(), str() and bool() are commonly used.",

            "5. Operators: Arithmetic operators perform calculations. Relational operators compare values. Logical operators combine conditions. Assignment operators update variable values.",

            "6. Input and Output: input() reads user input, while print() displays information. The input() function returns a string unless the value is converted.",

            "7. Conditional Statements: if, elif and else allow a program to select different execution paths based on conditions.",

            "8. Loops: A for loop iterates over a sequence or iterable. A while loop repeatedly executes as long as its condition remains true.",

            "9. Loop Control: break terminates a loop, continue skips the current iteration and pass acts as a placeholder statement.",

            "10. Strings: Strings are sequences of characters. Python supports indexing, slicing, concatenation, formatting and many built-in string methods.",

            "11. Lists: A list is an ordered, mutable collection that can contain multiple values. append(), insert(), remove() and pop() are common list methods.",

            "12. Tuples: A tuple is an ordered, immutable collection. It is useful when values should remain unchanged after creation.",

            "13. Sets: A set is an unordered collection of unique elements. It is useful for removing duplicates and performing union, intersection and difference operations.",

            "14. Dictionaries: Dictionaries store information in key-value pairs. They allow values to be accessed using their corresponding keys.",

            "15. Functions: A function is a reusable block of code defined using def. Functions can accept parameters and return results using the return statement.",

            "16. Lambda Functions: Lambda expressions create small anonymous functions. They are useful for simple operations and are often used with functions such as map() and filter().",

            "17. Modules and Packages: A module is a Python file containing reusable code. A package organizes related modules into a structured collection.",

            "18. Exception Handling: try, except, else and finally help manage errors. Exception handling prevents unexpected errors from immediately terminating the program.",

            "19. File Handling: Python supports reading and writing files using open(). Modes include r for reading, w for writing and a for appending.",

            "20. Object-Oriented Programming: Python supports classes and objects, inheritance, encapsulation and polymorphism. These concepts help organize larger applications.",

            "21. Inheritance: A child class can reuse attributes and methods of a parent class. This supports code reuse and hierarchical program design.",

            "22. Iterators and Generators: Iterators provide values one at a time. Generators use yield to produce values lazily, helping reduce memory usage.",

            "23. List Comprehension: List comprehension provides a concise way to create a list from an iterable, optionally applying a condition.",

            "24. Libraries: NumPy supports numerical computation, Pandas supports data analysis, Matplotlib supports visualization and Flask supports web application development.",

            "25. Applications: Python is used to develop websites, automate repetitive tasks, analyze datasets, build AI systems and create scripts for system administration."
        ],

        "example": """
        EXAMPLE 1: ADDING TWO NUMBERS

        a = 20
        b = 30
        total = a + b

        print("Total:", total)

        Output:
        Total: 50

        EXAMPLE 2: CONDITIONAL STATEMENT

        marks = 75

        if marks >= 40:
            print("Pass")
        else:
            print("Fail")

        Output:
        Pass

        EXAMPLE 3: LIST

        subjects = ["Python", "DBMS", "Java"]

        subjects.append("C++")

        print(subjects)

        Output:
        ['Python', 'DBMS', 'Java', 'C++']

        EXAMPLE 4: FUNCTION

        def square(number):
            return number * number

        print(square(5))

        Output:
        25

        These examples demonstrate variables, conditions, collections
        and reusable functions.
        """,

        "cards": [
            {"question": "Who developed Python?", "answer": "Guido van Rossum."},
            {"question": "Which keyword defines a function?", "answer": "def."},
            {"question": "Which symbol starts a single-line comment?", "answer": "#."},
            {"question": "What is the data type of True?", "answer": "bool."},
            {"question": "Which collection is mutable: list or tuple?", "answer": "List."},
            {"question": "Which collection stores unique elements?", "answer": "Set."},
            {"question": "Which keyword returns a value from a function?", "answer": "return."},
            {"question": "Which statement handles exceptions?", "answer": "try and except."},
            {"question": "Which function reads keyboard input?", "answer": "input()."},
            {"question": "Which keyword creates a class?", "answer": "class."},
            {"question": "Which keyword is used to create a generator value?", "answer": "yield."},
            {"question": "Which library is widely used for data analysis?", "answer": "Pandas."}
        ],

        "challenge": "Which Python collection stores unique values without allowing duplicates?",
        "answer": "Set"
    },


    "C Language": {
        "title": "C Programming Language",

        "intro": """
        C is a general-purpose procedural programming language
        developed by Dennis Ritchie at Bell Laboratories during the
        early 1970s. It is one of the foundational programming
        languages used in computer science education.

        C is known for its speed, efficiency and close relationship
        with computer memory. It provides features such as pointers,
        arrays, structures and dynamic memory allocation, which help
        programmers understand how computer systems manage data.

        C follows a structured programming approach. A program can
        be divided into smaller functions, making it easier to test,
        debug and maintain.

        C is used in operating systems, embedded systems, compilers,
        device drivers and other applications where performance and
        low-level control are important.
        """,

        "points": [
            "1. History of C: C was developed by Dennis Ritchie at Bell Laboratories. It became widely known through its use in developing the UNIX operating system.",

            "2. Structure of a C Program: A typical C program contains preprocessor directives, global declarations, the main() function and additional user-defined functions.",

            "3. Header Files: Header files provide declarations for library functions. For example, stdio.h provides standard input and output functions such as printf() and scanf().",

            "4. Variables: Variables are named memory locations used to store values. Each variable must have a declared data type.",

            "5. Data Types: Common basic types include int, char, float and double. C also supports derived and user-defined types.",

            "6. Constants: Constants represent values that should not change during program execution. The const keyword can be used to declare a constant variable.",

            "7. Input and Output: printf() displays formatted output, while scanf() reads formatted input from the standard input stream.",

            "8. Operators: C supports arithmetic, relational, logical, assignment, increment, decrement, conditional and bitwise operators.",

            "9. Decision Making: if, if-else, nested if and switch statements allow programs to choose actions based on conditions.",

            "10. Loops: for, while and do-while are used to repeat statements. The for loop is commonly used when the number of iterations is known.",

            "11. Arrays: An array stores multiple elements of the same data type in contiguous memory locations. Array indexing begins at zero.",

            "12. Strings: In C, a string is represented as an array of characters terminated by the null character '\\0'. String handling functions are available in string.h.",

            "13. Functions: Functions divide a program into reusable blocks. They may receive arguments and return values depending on their declarations.",

            "14. Recursion: Recursion occurs when a function calls itself. It is useful for problems that can be divided into smaller similar subproblems.",

            "15. Pointers: Pointers store memory addresses. They allow indirect access to data and are useful for arrays, functions and dynamic memory management.",

            "16. Pointer Arithmetic: Pointer arithmetic allows operations such as incrementing and decrementing pointers. The movement depends on the size of the pointed-to data type.",

            "17. Structures: A structure groups variables of different data types under a single name. It is useful for representing records such as student details.",

            "18. Unions: A union allows different members to share the same memory location. Its size is generally based on the largest member, with alignment considerations.",

            "19. Dynamic Memory Allocation: malloc(), calloc(), realloc() and free() are used to allocate, resize and release memory during program execution.",

            "20. Storage Classes: Storage classes such as auto, register, static and extern influence variable scope, lifetime and linkage.",

            "21. Preprocessor Directives: Directives such as #include and #define are processed before compilation. Macros can be defined using #define.",

            "22. File Handling: C supports file operations using FILE pointers and functions such as fopen(), fclose(), fprintf(), fscanf(), fread() and fwrite().",

            "23. Command Line Arguments: C programs can receive command-line information through argc and argv parameters in main().",

            "24. Compilation Process: A C program generally passes through preprocessing, compilation, assembly and linking before an executable is produced.",

            "25. Applications: C is widely used in operating systems, embedded devices, compilers, firmware and performance-sensitive software."
        ],

        "example": """
        EXAMPLE 1: ADDITION

        #include <stdio.h>

        int main() {
            int a = 10;
            int b = 20;

            printf("Sum = %d", a + b);

            return 0;
        }

        Output:
        Sum = 30

        EXAMPLE 2: FOR LOOP

        #include <stdio.h>

        int main() {
            int i;

            for (i = 1; i <= 5; i++) {
                printf("%d ", i);
            }

            return 0;
        }

        Output:
        1 2 3 4 5

        EXAMPLE 3: POINTER

        int number = 10;
        int *ptr = &number;

        printf("%d", *ptr);

        Output:
        10

        Here, ptr stores the address of number and *ptr accesses
        the value stored at that address.
        """,

        "cards": [
            {"question": "Who developed C?", "answer": "Dennis Ritchie."},
            {"question": "What is the entry point of a C program?", "answer": "main()."},
            {"question": "Which header file provides printf()?", "answer": "stdio.h."},
            {"question": "Which function reads formatted input?", "answer": "scanf()."},
            {"question": "What is an array?", "answer": "A collection of elements of the same data type."},
            {"question": "What is a pointer?", "answer": "A variable that stores a memory address."},
            {"question": "Which loop executes at least once?", "answer": "do-while loop."},
            {"question": "What is recursion?", "answer": "A function calling itself."},
            {"question": "Which function allocates memory dynamically?", "answer": "malloc()."},
            {"question": "Which function releases allocated memory?", "answer": "free()."},
            {"question": "What is a structure?", "answer": "A user-defined type that groups different data types."},
            {"question": "Which character terminates a C string?", "answer": "Null character '\\0'."}
        ],

        "challenge": "Which operator is used to access the value stored at the address held by a pointer?",
        "answer": "*"
    },


    "C++": {
        "title": "C++ Programming",

        "intro": """
        C++ is a general-purpose programming language developed by
        Bjarne Stroustrup as an extension of C. It supports procedural,
        object-oriented and generic programming approaches.

        One of the most important features of C++ is Object-Oriented
        Programming (OOP). OOP organizes software around classes and
        objects rather than only functions and procedures.

        C++ provides important concepts such as encapsulation,
        inheritance, polymorphism and abstraction. These features
        support reusable, modular and maintainable software.

        C++ is commonly used in game development, operating systems,
        desktop applications, embedded systems, simulations and
        performance-critical applications.
        """,

        "points": [
            "1. Features of C++: C++ supports object-oriented programming, generic programming, function overloading, operator overloading, templates and efficient memory management.",

            "2. Classes: A class is a user-defined blueprint containing data members and member functions. It defines the properties and operations of its objects.",

            "3. Objects: An object is an instance of a class. Each object can have its own data while sharing the class's defined behavior.",

            "4. Encapsulation: Encapsulation combines data and methods into one unit and restricts direct access using access specifiers such as private, public and protected.",

            "5. Abstraction: Abstraction hides implementation details and exposes essential functionality. It reduces complexity for users of a class.",

            "6. Inheritance: Inheritance allows a derived class to acquire members from a base class. C++ supports single, multiple, multilevel, hierarchical and hybrid inheritance.",

            "7. Polymorphism: Polymorphism allows one interface to represent different behaviors. It can be achieved through compile-time and runtime mechanisms.",

            "8. Function Overloading: Multiple functions can share the same name if their parameter lists differ. The compiler selects the appropriate function based on the arguments.",

            "9. Operator Overloading: C++ allows many existing operators to be given user-defined meanings for class objects. This makes custom types easier to use.",

            "10. Function Overriding: A derived class can provide its own implementation of a base-class virtual function. This supports runtime polymorphism.",

            "11. Constructors: A constructor is a special member function called automatically when an object is initialized. It can be default, parameterized or copy-based.",

            "12. Destructors: A destructor is called when an object is destroyed. It is commonly used to release resources owned by an object.",

            "13. Access Specifiers: public members can be accessed through the public interface, private members are restricted to the class and protected members are accessible to derived classes.",

            "14. Virtual Functions: A virtual function supports dynamic binding. When called through a base-class pointer or reference, the derived implementation can be selected at runtime.",

            "15. Abstract Classes: An abstract class contains at least one pure virtual function and cannot be instantiated directly. It provides a common interface for derived classes.",

            "16. Templates: Templates allow generic functions and classes to operate with different data types without rewriting the same logic.",

            "17. Exception Handling: try, throw and catch are used to detect and handle exceptional situations during program execution.",

            "18. Pointers and References: Pointers store addresses, while references provide alternative names for existing objects. Both are useful for passing data efficiently.",

            "19. Dynamic Memory: new allocates memory dynamically and delete releases it. Proper resource management is important to avoid memory leaks.",

            "20. Standard Template Library: STL provides containers, algorithms, iterators and function objects. Common containers include vector, list, stack, queue, map and set.",

            "21. File Handling: C++ provides stream classes such as ifstream, ofstream and fstream to read from and write to files.",

            "22. Namespaces: A namespace organizes identifiers and helps prevent naming conflicts. The standard library uses the std namespace.",

            "23. Recursion: A function can call itself to solve a problem through smaller instances. A base condition is required to stop recursion.",

            "24. Memory Management: C++ provides direct control over dynamic memory and also supports modern resource-management techniques such as smart pointers.",

            "25. Applications: C++ is used in game engines, simulation software, operating systems, embedded applications and high-performance systems."
        ],

        "example": """
        EXAMPLE 1: CLASS AND OBJECT

        #include <iostream>
        using namespace std;

        class Student {
        public:
            string name;

            void display() {
                cout << name;
            }
        };

        int main() {
            Student s;
            s.name = "Rahul";
            s.display();

            return 0;
        }

        Output:
        Rahul

        Student is a class and s is an object.

        EXAMPLE 2: INHERITANCE

        class Animal {
        public:
            void eat() {
                cout << "Eating";
            }
        };

        class Dog : public Animal {
        };

        Dog d;
        d.eat();

        The Dog class inherits the eat() function from Animal.

        EXAMPLE 3: FUNCTION OVERLOADING

        int add(int a, int b) {
            return a + b;
        }

        double add(double a, double b) {
            return a + b;
        }

        Both functions have the same name but different parameter
        types.
        """,

        "cards": [
            {"question": "Who developed C++?", "answer": "Bjarne Stroustrup."},
            {"question": "What is a class?", "answer": "A blueprint for creating objects."},
            {"question": "What is an object?", "answer": "An instance of a class."},
            {"question": "What is encapsulation?", "answer": "Combining data and methods while controlling access."},
            {"question": "What is inheritance?", "answer": "Acquiring properties and behavior from another class."},
            {"question": "What is polymorphism?", "answer": "The ability to represent different behaviors through a common interface."},
            {"question": "What is a constructor?", "answer": "A special member function used to initialize objects."},
            {"question": "What is a destructor?", "answer": "A special member function called when an object is destroyed."},
            {"question": "What is function overloading?", "answer": "Using the same function name with different parameter lists."},
            {"question": "What is a virtual function?", "answer": "A function that supports runtime polymorphism."},
            {"question": "Which operator allocates dynamic memory in C++?", "answer": "new."},
            {"question": "What does STL stand for?", "answer": "Standard Template Library."}
        ],

        "challenge": "Which OOP concept allows a derived class to acquire the properties of a base class?",
        "answer": "Inheritance"
    },


    "Java": {
        "title": "Java Programming",

        "intro": """
        Java is a high-level, class-based, object-oriented programming
        language developed by James Gosling and his team at Sun
        Microsystems. It was officially released in 1995.

        Java was designed with platform independence as one of its
        major goals. A Java program is compiled into bytecode, which
        can be executed by the Java Virtual Machine (JVM). This allows
        the same compiled program to run on different systems that
        support a compatible JVM.

        Java provides automatic memory management, exception handling,
        multithreading, security features and a large standard library.
        These capabilities make it suitable for developing large-scale
        and reliable applications.

        Java is widely used in enterprise software, web backends,
        Android development, banking applications and distributed
        systems.
        """,

        "points": [
            "1. Features of Java: Java is object-oriented, class-based, portable, robust and designed to support secure application development.",

            "2. Java Development Kit: JDK contains the compiler, development tools and runtime components needed to develop Java programs.",

            "3. Java Runtime Environment: JRE provides the runtime libraries and components required to execute Java applications.",

            "4. Java Virtual Machine: JVM loads and executes Java bytecode. It also handles tasks such as memory management and runtime checks.",

            "5. Java Compilation: Java source code stored in .java files is compiled by javac into bytecode stored in .class files. The JVM executes this bytecode.",

            "6. Variables: Variables store information that can be used and modified during program execution. Each variable has a declared data type.",

            "7. Data Types: Java has primitive data types such as byte, short, int, long, float, double, char and boolean. It also supports reference types.",

            "8. Operators: Java supports arithmetic, relational, logical, assignment, unary and bitwise operators.",

            "9. Conditional Statements: if, if-else, switch and related constructs control program execution based on conditions.",

            "10. Loops: for, while and do-while are used to repeat statements. Enhanced for loops make it easier to iterate through arrays and collections.",

            "11. Classes and Objects: A class defines fields and methods. An object is an instance of a class created using the new keyword.",

            "12. Constructors: Constructors initialize objects. They have the same name as the class and do not declare a return type.",

            "13. Encapsulation: Encapsulation protects an object's internal state by restricting direct access and providing controlled methods.",

            "14. Inheritance: Java supports class inheritance using extends. A subclass can reuse and extend the behavior of its superclass.",

            "15. Polymorphism: Method overloading provides compile-time polymorphism, while method overriding supports runtime polymorphism.",

            "16. Abstraction: Abstract classes and interfaces define essential behavior while hiding implementation details.",

            "17. Interfaces: An interface defines a contract that implementing classes agree to follow. Java supports implementing multiple interfaces.",

            "18. Packages: Packages organize related classes and interfaces. They help avoid naming conflicts and improve code organization.",

            "19. Exception Handling: try, catch, finally, throw and throws help handle errors and exceptional conditions.",

            "20. Collections Framework: Java provides collections such as ArrayList, LinkedList, HashSet, TreeSet and HashMap for managing groups of objects.",

            "21. Strings: String objects represent sequences of characters. Strings are immutable, meaning their contents cannot be changed after creation.",

            "22. Multithreading: Java allows multiple threads to execute concurrently. Threads can improve responsiveness and support concurrent tasks.",

            "23. Synchronization: Synchronization controls access to shared resources and helps prevent data inconsistency when multiple threads operate concurrently.",

            "24. Garbage Collection: The JVM automatically manages memory by identifying objects that are no longer reachable and reclaiming their memory.",

            "25. File Handling: Java provides classes such as File, FileReader, FileWriter, BufferedReader and other APIs for working with files.",

            "26. Applications: Java is used in enterprise applications, banking systems, web services, Android development and distributed software."
        ],

        "example": """
        EXAMPLE 1: BASIC JAVA PROGRAM

        class Main {
            public static void main(String[] args) {

                int a = 15;
                int b = 25;

                int sum = a + b;

                System.out.println("Sum = " + sum);
            }
        }

        Output:
        Sum = 40

        EXAMPLE 2: CLASS AND OBJECT

        class Student {
            String name;

            void display() {
                System.out.println(name);
            }
        }

        class Main {
            public static void main(String[] args) {
                Student s = new Student();
                s.name = "Priya";
                s.display();
            }
        }

        Output:
        Priya

        EXAMPLE 3: INHERITANCE

        class Animal {
            void eat() {
                System.out.println("Eating");
            }
        }

        class Dog extends Animal {
        }

        Dog d = new Dog();
        d.eat();

        Output:
        Eating

        These examples demonstrate Java program structure,
        object creation and inheritance.
        """,

        "cards": [
            {"question": "Who developed Java?", "answer": "James Gosling."},
            {"question": "What does JVM stand for?", "answer": "Java Virtual Machine."},
            {"question": "What does JDK stand for?", "answer": "Java Development Kit."},
            {"question": "What does JRE stand for?", "answer": "Java Runtime Environment."},
            {"question": "What is bytecode?", "answer": "Intermediate code generated by the Java compiler."},
            {"question": "Which keyword creates an object?", "answer": "new."},
            {"question": "Which keyword supports class inheritance?", "answer": "extends."},
            {"question": "Which keyword is used to implement an interface?", "answer": "implements."},
            {"question": "What is method overloading?", "answer": "Using the same method name with different parameter lists."},
            {"question": "What is garbage collection?", "answer": "Automatic reclamation of memory occupied by unreachable objects."},
            {"question": "Are Java strings mutable?", "answer": "No. String objects are immutable."},
            {"question": "Which block is used to handle exceptions?", "answer": "catch block."}
        ],

        "challenge": "Which Java component is responsible for executing bytecode?",
        "answer": "JVM"
    },


    "AIML": {
        "title": "Artificial Intelligence and Machine Learning",

        "intro": """
        Artificial Intelligence (AI) is a branch of computer science
        that focuses on creating computer systems capable of performing
        tasks that normally require human intelligence. These tasks
        include learning, reasoning, decision-making, language
        understanding, perception and problem-solving.

        Machine Learning (ML) is a subfield of Artificial Intelligence.
        It enables computer systems to learn patterns from data and
        improve their performance without requiring programmers to
        write separate rules for every possible situation.

        Deep Learning is a further subfield of Machine Learning that
        uses artificial neural networks with multiple layers to learn
        complex patterns from large amounts of data.

        AI and ML are used in voice assistants, fraud detection,
        recommendation systems, medical image analysis, autonomous
        vehicles, language translation, robotics and chatbots.

        These technologies are changing many industries by supporting
        automation, prediction, intelligent decision-making and the
        analysis of large datasets.
        """,

        "points": [
            "1. Artificial Intelligence: AI enables machines to perform tasks such as reasoning, planning, learning, problem-solving and decision-making.",

            "2. Types of AI: Narrow AI is designed for specific tasks, while Artificial General Intelligence refers to a hypothetical system capable of broad human-like intellectual abilities.",

            "3. Machine Learning: ML algorithms identify patterns in training data and use those patterns to make predictions, classifications or decisions on new data.",

            "4. Relationship Between AI and ML: AI is the broader field of intelligent computer systems. ML is one approach used to build AI systems by learning from data.",

            "5. Supervised Learning: Supervised learning trains a model using labelled examples. Each training example contains input data and its expected output.",

            "6. Classification: Classification is a supervised learning task in which the model predicts a category. Examples include identifying spam emails and classifying images.",

            "7. Regression: Regression predicts continuous numerical values. Examples include predicting house prices, temperature and sales revenue.",

            "8. Unsupervised Learning: Unsupervised learning analyzes unlabelled data to identify hidden patterns, structures and similarities.",

            "9. Clustering: Clustering groups similar data points together. It is useful in customer segmentation, document grouping and pattern discovery.",

            "10. Reinforcement Learning: An agent learns through interactions with an environment. It receives rewards or penalties and tries to improve its actions over time.",

            "11. Deep Learning: Deep learning uses neural networks containing multiple layers. It is especially useful for complex tasks involving images, speech and language.",

            "12. Artificial Neural Networks: Neural networks consist of interconnected artificial neurons organized into layers. They learn by adjusting connection weights during training.",

            "13. Natural Language Processing: NLP enables computers to process, understand and generate human language. Examples include chatbots, translation and sentiment analysis.",

            "14. Computer Vision: Computer vision enables computers to extract useful information from images and videos. Applications include object detection and medical image analysis.",

            "15. Robotics: Robotics combines mechanical systems, sensors, control and intelligent algorithms to build machines capable of performing physical tasks.",

            "16. Training Data: Training data is the dataset used to teach a machine learning model. Its quality and representativeness strongly influence model performance.",

            "17. Testing Data: Testing data is used to evaluate how well a trained model performs on data that was not used during training.",

            "18. Features and Labels: Features are input variables used by a model. Labels represent the expected output in supervised learning.",

            "19. Overfitting: Overfitting occurs when a model learns training data too closely, including noise, and performs poorly on unseen data.",

            "20. Underfitting: Underfitting occurs when a model is too simple to capture important patterns in the data.",

            "21. Model Evaluation: Classification models may be evaluated using accuracy, precision, recall and F1-score. Regression models may use MAE, MSE and RMSE.",

            "22. Data Preprocessing: Data preprocessing includes cleaning missing values, removing duplicates, encoding categorical information and scaling numerical features.",

            "23. Recommendation Systems: Recommendation systems analyze user behavior and item characteristics to suggest relevant products, movies, music or content.",

            "24. Ethical AI: Responsible AI considers fairness, privacy, transparency, safety and accountability when designing and using intelligent systems.",

            "25. Applications: AI and ML are used in healthcare, banking, agriculture, education, cybersecurity, transportation and many other fields."
        ],

        "example": """
        EXAMPLE 1: EMAIL SPAM DETECTION

        A machine learning system is trained using emails labelled
        as spam or not spam.

        It learns patterns from the training examples, such as
        suspicious words, links and sender information.

        When a new email arrives, the model predicts whether it
        should be classified as spam.

        This is an example of supervised classification.

        EXAMPLE 2: HOUSE PRICE PREDICTION

        A model is trained using information such as house size,
        location, number of rooms and previous selling prices.

        It learns relationships between these features and house
        prices and predicts the price of a new property.

        This is an example of regression.

        EXAMPLE 3: CUSTOMER SEGMENTATION

        A business groups customers based on purchasing behavior
        without providing predefined customer categories.

        A clustering algorithm identifies groups of similar customers.

        This is an example of unsupervised learning.

        EXAMPLE 4: MOVIE RECOMMENDATION

        A streaming platform studies a user's viewing history,
        ratings and preferences to recommend relevant movies.

        This is an application of a recommendation system.
        """,

        "cards": [
            {"question": "What does AI stand for?", "answer": "Artificial Intelligence."},
            {"question": "What is Machine Learning?", "answer": "A field of AI that allows systems to learn patterns from data."},
            {"question": "What is supervised learning?", "answer": "Learning from labelled training data."},
            {"question": "What is unsupervised learning?", "answer": "Finding patterns in unlabelled data."},
            {"question": "What is reinforcement learning?", "answer": "Learning through actions, rewards and penalties."},
            {"question": "What is classification?", "answer": "Predicting a category or class for an input."},
            {"question": "What is regression?", "answer": "Predicting a continuous numerical value."},
            {"question": "What is clustering?", "answer": "Grouping similar data points together."},
            {"question": "What is Deep Learning?", "answer": "A subset of ML based on multi-layered neural networks."},
            {"question": "What is NLP?", "answer": "Natural Language Processing."},
            {"question": "What is computer vision?", "answer": "The field that enables computers to analyze and understand images and videos."},
            {"question": "What is overfitting?", "answer": "When a model learns training data too closely and performs poorly on unseen data."},
            {"question": "What is training data?", "answer": "Data used to train a machine learning model."},
            {"question": "What is a feature?", "answer": "An input variable used by a machine learning model."}
        ],

        "challenge": "Which type of machine learning uses labelled training data?",
        "answer": "Supervised Learning"
    }
}
