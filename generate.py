import psycopg2
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

# Hardcoded credentials
DB_NAME = "testdb"
DB_USER = "testuser"
DB_PASSWORD = "testpass"
DB_HOST = "localhost"

# Predefined data categories
DATA_CATEGORIES = [
    "Bookstore",
    "Hospital",
    "HRM",
    "E-commerce",
    "School",
    "Banking",
    "Logistics",
    "Social Media",
    "Movie Database",
    "Sports League",
    "Travel Agency",
    "Inventory Management",
    "Restaurant",
]


def create_bookstore(cur):
    # Drop old tables
    cur.execute("DROP TABLE IF EXISTS orders CASCADE;")
    cur.execute("DROP TABLE IF EXISTS books CASCADE;")
    cur.execute("DROP TABLE IF EXISTS authors CASCADE;")
    cur.execute("DROP TABLE IF EXISTS customers CASCADE;")

    # Create tables
    cur.execute(
        """
        CREATE TABLE authors (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            country VARCHAR(100)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE books (
            id SERIAL PRIMARY KEY,
            title VARCHAR(200),
            genre VARCHAR(50),
            price NUMERIC(6,2),
            author_id INT REFERENCES authors(id)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE customers (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100),
            address TEXT
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE orders (
            id SERIAL PRIMARY KEY,
            customer_id INT REFERENCES customers(id),
            book_id INT REFERENCES books(id),
            quantity INT,
            order_date DATE
        );
    """
    )

    # Insert data
    author_ids = []
    for _ in range(20):
        cur.execute(
            "INSERT INTO authors (name, country) VALUES (%s, %s) RETURNING id",
            (fake.name(), fake.country()),
        )
        author_ids.append(cur.fetchone()[0])

    book_ids = []
    genres = ["Fiction", "Science", "Fantasy", "History", "Romance", "Horror"]
    for _ in range(50):
        cur.execute(
            "INSERT INTO books (title, genre, price, author_id) VALUES (%s, %s, %s, %s) RETURNING id",
            (
                fake.sentence(nb_words=3),
                random.choice(genres),
                round(random.uniform(5, 100), 2),
                random.choice(author_ids),
            ),
        )
        book_ids.append(cur.fetchone()[0])

    customer_ids = []
    for _ in range(30):
        cur.execute(
            "INSERT INTO customers (name, email, address) VALUES (%s, %s, %s) RETURNING id",
            (fake.name(), fake.email(), fake.address()),
        )
        customer_ids.append(cur.fetchone()[0])

    for _ in range(100):
        cur.execute(
            "INSERT INTO orders (customer_id, book_id, quantity, order_date) VALUES (%s, %s, %s, %s)",
            (
                random.choice(customer_ids),
                random.choice(book_ids),
                random.randint(1, 5),
                fake.date_this_decade(),
            ),
        )


def create_hospital(cur):
    cur.execute("DROP TABLE IF EXISTS patients CASCADE;")
    cur.execute("DROP TABLE IF EXISTS doctors CASCADE;")
    cur.execute("DROP TABLE IF EXISTS appointments CASCADE;")

    cur.execute(
        """
        CREATE TABLE patients (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            age INT,
            gender VARCHAR(10),
            contact VARCHAR(50)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE doctors (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            specialization VARCHAR(50)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE appointments (
            id SERIAL PRIMARY KEY,
            patient_id INT REFERENCES patients(id),
            doctor_id INT REFERENCES doctors(id),
            appointment_date DATE
        );
    """
    )

    patient_ids = []
    for _ in range(30):
        cur.execute(
            "INSERT INTO patients (name, age, gender, contact) VALUES (%s, %s, %s, %s) RETURNING id",
            (
                fake.name(),
                random.randint(1, 90),
                random.choice(["Male", "Female"]),
                fake.phone_number(),
            ),
        )
        patient_ids.append(cur.fetchone()[0])

    doctor_ids = []
    specializations = ["Cardiology", "Neurology", "Orthopedics", "Dermatology"]
    for _ in range(10):
        cur.execute(
            "INSERT INTO doctors (name, specialization) VALUES (%s, %s) RETURNING id",
            (fake.name(), random.choice(specializations)),
        )
        doctor_ids.append(cur.fetchone()[0])

    for _ in range(50):
        cur.execute(
            "INSERT INTO appointments (patient_id, doctor_id, appointment_date) VALUES (%s, %s, %s)",
            (
                random.choice(patient_ids),
                random.choice(doctor_ids),
                fake.date_this_year(),
            ),
        )


def create_hrm(cur):
    cur.execute("DROP TABLE IF EXISTS employees CASCADE;")
    cur.execute("DROP TABLE IF EXISTS departments CASCADE;")
    cur.execute("DROP TABLE IF EXISTS salaries CASCADE;")

    cur.execute(
        """
        CREATE TABLE departments (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE employees (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            department_id INT REFERENCES departments(id),
            position VARCHAR(50),
            hire_date DATE
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE salaries (
            id SERIAL PRIMARY KEY,
            employee_id INT REFERENCES employees(id),
            amount NUMERIC(10,2),
            pay_date DATE
        );
    """
    )

    dept_ids = []
    departments = ["IT", "HR", "Finance", "Marketing"]
    for dept in departments:
        cur.execute("INSERT INTO departments (name) VALUES (%s) RETURNING id", (dept,))
        dept_ids.append(cur.fetchone()[0])

    emp_ids = []
    for _ in range(20):
        cur.execute(
            "INSERT INTO employees (name, department_id, position, hire_date) VALUES (%s, %s, %s, %s) RETURNING id",
            (fake.name(), random.choice(dept_ids), fake.job(), fake.date_this_decade()),
        )
        emp_ids.append(cur.fetchone()[0])

    for emp_id in emp_ids:
        cur.execute(
            "INSERT INTO salaries (employee_id, amount, pay_date) VALUES (%s, %s, %s)",
            (emp_id, round(random.uniform(3000, 15000), 2), fake.date_this_year()),
        )


def create_ecommerce(cur):
    cur.execute("DROP TABLE IF EXISTS customers CASCADE;")
    cur.execute("DROP TABLE IF EXISTS products CASCADE;")
    cur.execute("DROP TABLE IF EXISTS orders CASCADE;")
    cur.execute("DROP TABLE IF EXISTS order_items CASCADE;")

    cur.execute(
        """
        CREATE TABLE customers (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100),
            address TEXT
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE products (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            category VARCHAR(50),
            price NUMERIC(10,2),
            stock INT
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE orders (
            id SERIAL PRIMARY KEY,
            customer_id INT REFERENCES customers(id),
            order_date DATE
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE order_items (
            id SERIAL PRIMARY KEY,
            order_id INT REFERENCES orders(id),
            product_id INT REFERENCES products(id),
            quantity INT
        );
    """
    )

    customer_ids = []
    for _ in range(30):
        cur.execute(
            "INSERT INTO customers (name, email, address) VALUES (%s, %s, %s) RETURNING id",
            (fake.name(), fake.email(), fake.address()),
        )
        customer_ids.append(cur.fetchone()[0])

    product_ids = []
    categories = ["Electronics", "Clothing", "Books", "Home", "Toys"]
    for _ in range(50):
        cur.execute(
            "INSERT INTO products (name, category, price, stock) VALUES (%s, %s, %s, %s) RETURNING id",
            (
                fake.word().capitalize(),
                random.choice(categories),
                round(random.uniform(10, 500), 2),
                random.randint(10, 100),
            ),
        )
        product_ids.append(cur.fetchone()[0])

    for _ in range(50):
        cur.execute(
            "INSERT INTO orders (customer_id, order_date) VALUES (%s, %s) RETURNING id",
            (random.choice(customer_ids), fake.date_this_year()),
        )
        order_id = cur.fetchone()[0]
        for _ in range(random.randint(1, 5)):
            cur.execute(
                "INSERT INTO order_items (order_id, product_id, quantity) VALUES (%s, %s, %s)",
                (order_id, random.choice(product_ids), random.randint(1, 3)),
            )


def create_school(cur):
    cur.execute("DROP TABLE IF EXISTS students CASCADE;")
    cur.execute("DROP TABLE IF EXISTS teachers CASCADE;")
    cur.execute("DROP TABLE IF EXISTS classes CASCADE;")
    cur.execute("DROP TABLE IF EXISTS enrollments CASCADE;")

    cur.execute(
        """
        CREATE TABLE students (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            age INT,
            grade VARCHAR(10)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE teachers (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            subject VARCHAR(50)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE classes (
            id SERIAL PRIMARY KEY,
            name VARCHAR(50),
            teacher_id INT REFERENCES teachers(id)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE enrollments (
            id SERIAL PRIMARY KEY,
            student_id INT REFERENCES students(id),
            class_id INT REFERENCES classes(id)
        );
    """
    )

    student_ids = []
    for _ in range(50):
        cur.execute(
            "INSERT INTO students (name, age, grade) VALUES (%s, %s, %s) RETURNING id",
            (fake.name(), random.randint(6, 18), f"Grade {random.randint(1,12)}"),
        )
        student_ids.append(cur.fetchone()[0])

    teacher_ids = []
    subjects = ["Math", "English", "Science", "History", "Art"]
    for _ in range(10):
        cur.execute(
            "INSERT INTO teachers (name, subject) VALUES (%s, %s) RETURNING id",
            (fake.name(), random.choice(subjects)),
        )
        teacher_ids.append(cur.fetchone()[0])

    class_ids = []
    for i in range(5):
        cur.execute(
            "INSERT INTO classes (name, teacher_id) VALUES (%s, %s) RETURNING id",
            (f"Class {i+1}", random.choice(teacher_ids)),
        )
        class_ids.append(cur.fetchone()[0])

    for student_id in student_ids:
        cur.execute(
            "INSERT INTO enrollments (student_id, class_id) VALUES (%s, %s)",
            (student_id, random.choice(class_ids)),
        )


def create_banking(cur):
    cur.execute("DROP TABLE IF EXISTS customers CASCADE;")
    cur.execute("DROP TABLE IF EXISTS accounts CASCADE;")
    cur.execute("DROP TABLE IF EXISTS transactions CASCADE;")

    cur.execute(
        """
        CREATE TABLE customers (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100),
            phone VARCHAR(50)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE accounts (
            id SERIAL PRIMARY KEY,
            customer_id INT REFERENCES customers(id),
            account_type VARCHAR(50),
            balance NUMERIC(12,2)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE transactions (
            id SERIAL PRIMARY KEY,
            account_id INT REFERENCES accounts(id),
            transaction_type VARCHAR(10),
            amount NUMERIC(12,2),
            transaction_date DATE
        );
    """
    )

    customer_ids = []
    for _ in range(30):
        cur.execute(
            "INSERT INTO customers (name, email, phone) VALUES (%s, %s, %s) RETURNING id",
            (fake.name(), fake.email(), fake.phone_number()),
        )
        customer_ids.append(cur.fetchone()[0])

    account_ids = []
    types = ["Savings", "Checking"]
    for customer_id in customer_ids:
        for _ in range(random.randint(1, 2)):
            cur.execute(
                "INSERT INTO accounts (customer_id, account_type, balance) VALUES (%s, %s, %s) RETURNING id",
                (
                    customer_id,
                    random.choice(types),
                    round(random.uniform(1000, 50000), 2),
                ),
            )
            account_ids.append(cur.fetchone()[0])

    for _ in range(50):
        cur.execute(
            "INSERT INTO transactions (account_id, transaction_type, amount, transaction_date) VALUES (%s, %s, %s, %s)",
            (
                random.choice(account_ids),
                random.choice(["Deposit", "Withdrawal"]),
                round(random.uniform(100, 5000), 2),
                fake.date_this_year(),
            ),
        )


def create_logistics(cur):
    cur.execute("DROP TABLE IF EXISTS shipments CASCADE;")
    cur.execute("DROP TABLE IF EXISTS drivers CASCADE;")
    cur.execute("DROP TABLE IF EXISTS vehicles CASCADE;")

    cur.execute(
        """
        CREATE TABLE drivers (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            license_number VARCHAR(50)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE vehicles (
            id SERIAL PRIMARY KEY,
            plate_number VARCHAR(20),
            type VARCHAR(50)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE shipments (
            id SERIAL PRIMARY KEY,
            vehicle_id INT REFERENCES vehicles(id),
            driver_id INT REFERENCES drivers(id),
            origin VARCHAR(100),
            destination VARCHAR(100),
            shipment_date DATE
        );
    """
    )

    driver_ids = []
    for _ in range(15):
        cur.execute(
            "INSERT INTO drivers (name, license_number) VALUES (%s, %s) RETURNING id",
            (fake.name(), fake.bothify(text="??######")),
        )
        driver_ids.append(cur.fetchone()[0])

    vehicle_ids = []
    types = ["Truck", "Van", "Bike"]
    for _ in range(10):
        cur.execute(
            "INSERT INTO vehicles (plate_number, type) VALUES (%s, %s) RETURNING id",
            (fake.bothify(text="???-####"), random.choice(types)),
        )
        vehicle_ids.append(cur.fetchone()[0])

    for _ in range(30):
        cur.execute(
            "INSERT INTO shipments (vehicle_id, driver_id, origin, destination, shipment_date) VALUES (%s, %s, %s, %s, %s)",
            (
                random.choice(vehicle_ids),
                random.choice(driver_ids),
                fake.city(),
                fake.city(),
                fake.date_this_year(),
            ),
        )


def create_social_media(cur):
    cur.execute("DROP TABLE IF EXISTS users CASCADE;")
    cur.execute("DROP TABLE IF EXISTS posts CASCADE;")
    cur.execute("DROP TABLE IF EXISTS comments CASCADE;")
    cur.execute("DROP TABLE IF EXISTS likes CASCADE;")

    cur.execute(
        """
        CREATE TABLE users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE posts (
            id SERIAL PRIMARY KEY,
            user_id INT REFERENCES users(id),
            content TEXT,
            post_date DATE
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE comments (
            id SERIAL PRIMARY KEY,
            post_id INT REFERENCES posts(id),
            user_id INT REFERENCES users(id),
            comment TEXT,
            comment_date DATE
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE likes (
            id SERIAL PRIMARY KEY,
            post_id INT REFERENCES posts(id),
            user_id INT REFERENCES users(id)
        );
    """
    )

    user_ids = []
    for _ in range(30):
        cur.execute(
            "INSERT INTO users (name, email) VALUES (%s, %s) RETURNING id",
            (fake.name(), fake.email()),
        )
        user_ids.append(cur.fetchone()[0])

    post_ids = []
    for _ in range(50):
        cur.execute(
            "INSERT INTO posts (user_id, content, post_date) VALUES (%s, %s, %s) RETURNING id",
            (
                random.choice(user_ids),
                fake.text(max_nb_chars=200),
                fake.date_this_year(),
            ),
        )
        post_ids.append(cur.fetchone()[0])

    for _ in range(100):
        cur.execute(
            "INSERT INTO comments (post_id, user_id, comment, comment_date) VALUES (%s, %s, %s, %s)",
            (
                random.choice(post_ids),
                random.choice(user_ids),
                fake.sentence(),
                fake.date_this_year(),
            ),
        )

    for _ in range(150):
        cur.execute(
            "INSERT INTO likes (post_id, user_id) VALUES (%s, %s)",
            (random.choice(post_ids), random.choice(user_ids)),
        )


def create_movie_database(cur):
    cur.execute("DROP TABLE IF EXISTS movies CASCADE;")
    cur.execute("DROP TABLE IF EXISTS actors CASCADE;")
    cur.execute("DROP TABLE IF EXISTS movie_cast CASCADE;")
    cur.execute("DROP TABLE IF EXISTS directors CASCADE;")

    cur.execute(
        """
        CREATE TABLE actors (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            dob DATE
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE directors (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            dob DATE
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE movies (
            id SERIAL PRIMARY KEY,
            title VARCHAR(200),
            genre VARCHAR(50),
            release_year INT,
            director_id INT REFERENCES directors(id)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE movie_cast (
            id SERIAL PRIMARY KEY,
            movie_id INT REFERENCES movies(id),
            actor_id INT REFERENCES actors(id)
        );
    """
    )

    actor_ids = []
    for _ in range(30):
        cur.execute(
            "INSERT INTO actors (name, dob) VALUES (%s, %s) RETURNING id",
            (fake.name(), fake.date_of_birth(minimum_age=20, maximum_age=80)),
        )
        actor_ids.append(cur.fetchone()[0])

    director_ids = []
    for _ in range(10):
        cur.execute(
            "INSERT INTO directors (name, dob) VALUES (%s, %s) RETURNING id",
            (fake.name(), fake.date_of_birth(minimum_age=30, maximum_age=80)),
        )
        director_ids.append(cur.fetchone()[0])

    movie_ids = []
    genres = ["Action", "Comedy", "Drama", "Horror", "Sci-Fi"]
    for _ in range(20):
        cur.execute(
            "INSERT INTO movies (title, genre, release_year, director_id) VALUES (%s, %s, %s, %s) RETURNING id",
            (
                fake.sentence(nb_words=3),
                random.choice(genres),
                random.randint(1980, 2025),
                random.choice(director_ids),
            ),
        )
        movie_ids.append(cur.fetchone()[0])

    for movie_id in movie_ids:
        for _ in range(random.randint(2, 5)):
            cur.execute(
                "INSERT INTO movie_cast (movie_id, actor_id) VALUES (%s, %s)",
                (movie_id, random.choice(actor_ids)),
            )


def create_sports_league(cur):
    cur.execute("DROP TABLE IF EXISTS teams CASCADE;")
    cur.execute("DROP TABLE IF EXISTS players CASCADE;")
    cur.execute("DROP TABLE IF EXISTS matches CASCADE;")
    cur.execute("DROP TABLE IF EXISTS scores CASCADE;")

    cur.execute(
        """
        CREATE TABLE teams (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            city VARCHAR(100)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE players (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            team_id INT REFERENCES teams(id),
            position VARCHAR(50)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE matches (
            id SERIAL PRIMARY KEY,
            team1_id INT REFERENCES teams(id),
            team2_id INT REFERENCES teams(id),
            match_date DATE
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE scores (
            id SERIAL PRIMARY KEY,
            match_id INT REFERENCES matches(id),
            team_id INT REFERENCES teams(id),
            points INT
        );
    """
    )

    team_ids = []
    for _ in range(6):
        cur.execute(
            "INSERT INTO teams (name, city) VALUES (%s, %s) RETURNING id",
            (fake.word().capitalize(), fake.city()),
        )
        team_ids.append(cur.fetchone()[0])

    player_ids = []
    positions = ["Forward", "Midfielder", "Defender", "Goalkeeper"]
    for team_id in team_ids:
        for _ in range(10):
            cur.execute(
                "INSERT INTO players (name, team_id, position) VALUES (%s, %s, %s) RETURNING id",
                (fake.name(), team_id, random.choice(positions)),
            )
            player_ids.append(cur.fetchone()[0])

    match_ids = []
    for _ in range(10):
        t1, t2 = random.sample(team_ids, 2)
        cur.execute(
            "INSERT INTO matches (team1_id, team2_id, match_date) VALUES (%s, %s, %s) RETURNING id",
            (t1, t2, fake.date_this_year()),
        )
        match_ids.append(cur.fetchone()[0])

    for match_id in match_ids:
        t1, t2 = cur.execute(
            "SELECT team1_id, team2_id FROM matches WHERE id=%s", (match_id,)
        ).fetchone()
        cur.execute(
            "INSERT INTO scores (match_id, team_id, points) VALUES (%s, %s, %s)",
            (match_id, t1, random.randint(0, 5)),
        )
        cur.execute(
            "INSERT INTO scores (match_id, team_id, points) VALUES (%s, %s, %s)",
            (match_id, t2, random.randint(0, 5)),
        )


def create_travel_agency(cur):
    cur.execute("DROP TABLE IF EXISTS customers CASCADE;")
    cur.execute("DROP TABLE IF EXISTS trips CASCADE;")
    cur.execute("DROP TABLE IF EXISTS bookings CASCADE;")

    cur.execute(
        """
        CREATE TABLE customers (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE trips (
            id SERIAL PRIMARY KEY,
            destination VARCHAR(100),
            start_date DATE,
            end_date DATE,
            price NUMERIC(10,2)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE bookings (
            id SERIAL PRIMARY KEY,
            customer_id INT REFERENCES customers(id),
            trip_id INT REFERENCES trips(id),
            booking_date DATE
        );
    """
    )

    customer_ids = []
    for _ in range(30):
        cur.execute(
            "INSERT INTO customers (name, email) VALUES (%s, %s) RETURNING id",
            (fake.name(), fake.email()),
        )
        customer_ids.append(cur.fetchone()[0])

    trip_ids = []
    for _ in range(20):
        start = fake.date_this_year()
        end = start + timedelta(days=random.randint(3, 15))
        cur.execute(
            "INSERT INTO trips (destination, start_date, end_date, price) VALUES (%s, %s, %s, %s) RETURNING id",
            (fake.city(), start, end, round(random.uniform(500, 5000), 2)),
        )
        trip_ids.append(cur.fetchone()[0])

    for _ in range(50):
        cur.execute(
            "INSERT INTO bookings (customer_id, trip_id, booking_date) VALUES (%s, %s, %s)",
            (
                random.choice(customer_ids),
                random.choice(trip_ids),
                fake.date_this_year(),
            ),
        )


def create_inventory_management(cur):
    cur.execute("DROP TABLE IF EXISTS products CASCADE;")
    cur.execute("DROP TABLE IF EXISTS suppliers CASCADE;")
    cur.execute("DROP TABLE IF EXISTS stock_movements CASCADE;")

    cur.execute(
        """
        CREATE TABLE suppliers (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            contact VARCHAR(100)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE products (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            category VARCHAR(50),
            supplier_id INT REFERENCES suppliers(id),
            stock INT
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE stock_movements (
            id SERIAL PRIMARY KEY,
            product_id INT REFERENCES products(id),
            movement_type VARCHAR(10),
            quantity INT,
            movement_date DATE
        );
    """
    )

    supplier_ids = []
    for _ in range(10):
        cur.execute(
            "INSERT INTO suppliers (name, contact) VALUES (%s, %s) RETURNING id",
            (fake.company(), fake.phone_number()),
        )
        supplier_ids.append(cur.fetchone()[0])

    product_ids = []
    categories = ["Electronics", "Furniture", "Office Supplies", "Clothing"]
    for _ in range(30):
        cur.execute(
            "INSERT INTO products (name, category, supplier_id, stock) VALUES (%s, %s, %s, %s) RETURNING id",
            (
                fake.word().capitalize(),
                random.choice(categories),
                random.choice(supplier_ids),
                random.randint(10, 100),
            ),
        )
        product_ids.append(cur.fetchone()[0])

    for _ in range(50):
        cur.execute(
            "INSERT INTO stock_movements (product_id, movement_type, quantity, movement_date) VALUES (%s, %s, %s, %s)",
            (
                random.choice(product_ids),
                random.choice(["IN", "OUT"]),
                random.randint(1, 20),
                fake.date_this_year(),
            ),
        )


def create_restaurant(cur):
    cur.execute("DROP TABLE IF EXISTS customers CASCADE;")
    cur.execute("DROP TABLE IF EXISTS menu_items CASCADE;")
    cur.execute("DROP TABLE IF EXISTS orders CASCADE;")
    cur.execute("DROP TABLE IF EXISTS order_items CASCADE;")

    cur.execute(
        """
        CREATE TABLE customers (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            contact VARCHAR(100)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE menu_items (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            category VARCHAR(50),
            price NUMERIC(6,2)
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE orders (
            id SERIAL PRIMARY KEY,
            customer_id INT REFERENCES customers(id),
            order_date DATE
        );
    """
    )
    cur.execute(
        """
        CREATE TABLE order_items (
            id SERIAL PRIMARY KEY,
            order_id INT REFERENCES orders(id),
            menu_item_id INT REFERENCES menu_items(id),
            quantity INT
        );
    """
    )

    customer_ids = []
    for _ in range(20):
        cur.execute(
            "INSERT INTO customers (name, contact) VALUES (%s, %s) RETURNING id",
            (fake.name(), fake.phone_number()),
        )
        customer_ids.append(cur.fetchone()[0])

    menu_ids = []
    categories = ["Appetizer", "Main Course", "Dessert", "Beverage"]
    for _ in range(25):
        cur.execute(
            "INSERT INTO menu_items (name, category, price) VALUES (%s, %s, %s) RETURNING id",
            (
                fake.word().capitalize(),
                random.choice(categories),
                round(random.uniform(5, 50), 2),
            ),
        )
        menu_ids.append(cur.fetchone()[0])

    for _ in range(50):
        cur.execute(
            "INSERT INTO orders (customer_id, order_date) VALUES (%s, %s) RETURNING id",
            (random.choice(customer_ids), fake.date_this_year()),
        )
        order_id = cur.fetchone()[0]
        for _ in range(random.randint(1, 4)):
            cur.execute(
                "INSERT INTO order_items (order_id, menu_item_id, quantity) VALUES (%s, %s, %s)",
                (order_id, random.choice(menu_ids), random.randint(1, 3)),
            )


# Mapping categories to functions
CATEGORY_FUNCTIONS = {
    "Bookstore": create_bookstore,
    "Hospital": create_hospital,
    "HRM": create_hrm,
    "E-commerce": create_ecommerce,
    "School": create_school,
    "Banking": create_banking,
    "Logistics": create_logistics,
    "Social Media": create_social_media,
    "Movie Database": create_movie_database,
    "Sports League": create_sports_league,
    "Travel Agency": create_travel_agency,
    "Inventory Management": create_inventory_management,
    "Restaurant": create_restaurant,
}


def main():
    port = input("Enter the PostgreSQL port to connect to: ")
    try:
        port = int(port)
    except ValueError:
        print("Invalid port number.")
        return

    print("\nSelect the type of data to insert:")
    for i, cat in enumerate(DATA_CATEGORIES, start=1):
        print(f"{i}. {cat}")

    choice = input("Enter your choice number: ")
    try:
        choice = int(choice)
        if not (1 <= choice <= len(DATA_CATEGORIES)):
            raise ValueError
    except ValueError:
        print("Invalid choice.")
        return

    category = DATA_CATEGORIES[choice - 1]

    # Connect to DB
    conn = psycopg2.connect(
        dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD, host=DB_HOST, port=port
    )
    cur = conn.cursor()

    if category in CATEGORY_FUNCTIONS:
        CATEGORY_FUNCTIONS[category](cur)
        conn.commit()
        print(f"{category} data inserted successfully.")
    else:
        print(
            f"No data insertion logic defined for '{category}'. You can add it in the script."
        )

    cur.close()
    conn.close()


if __name__ == "__main__":
    main()
