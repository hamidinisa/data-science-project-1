import psycopg2

## Bu değeri localinde çalışırken kendi passwordün yap. Ama kodu pushlarken 'postgres' olarak bırak.
password = 'nisa.nis1A'

## Tabloları ayrı bir schema'ya kurduysan (README → "İpucu: Ayrı Schema Kullanmak") burayı o schema'nın adı yap.
## Pushlarken değiştirmene gerek yok.
schema = 'public'

def connect_db():
    conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="postgres",
    user="postgres",
    password=password,
    options=f"-c search_path={schema},public")
    return conn


def question_1_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("SELECT customer_name, country FROM customers;")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_2_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("""select * from orders
    ORDER BY total_amount DESC
    limit 5;""")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_3_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("""SELECT product_name,price FROM products
ORDER BY price ASC 
LIMIT 3;""")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_4_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("""select * from customers
order by signup_date ASC;""")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_5_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("""select product_name, stock_quantity from products
order by stock_quantity DESC
LIMIT 1 ;""")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_6_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("""select * from orders 
order by order_date DESC
LIMIT 1;"""
)
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_7_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("""
select product_name from products
order by product_name ASC;""")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_8_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("""select customer_id, email from customers 
order by customer_id ASC
limit 5 ;""")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_9_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("""select order_id, total_amount from orders
order by total_amount ASC
limit 3 ;""")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_10_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("""select * from customers 
where country = 'Turkey'
order by customer_name ASC;""")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data
