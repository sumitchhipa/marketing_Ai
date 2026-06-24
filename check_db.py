from database.connection import get_connection


def show_campaigns():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM campaigns")

    rows = cursor.fetchall()

    print("\n===== CAMPAIGNS =====\n")

    for row in rows:

        print(dict(row))

    conn.close()


def show_performance():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM performance")

    rows = cursor.fetchall()

    print("\n===== PERFORMANCE =====\n")

    for row in rows:

        print(dict(row))

    conn.close()


def show_recommendations():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM recommendations")

    rows = cursor.fetchall()

    print("\n===== RECOMMENDATIONS =====\n")

    for row in rows:

        print(dict(row))

    conn.close()


if __name__ == "__main__":

    show_campaigns()

    show_performance()

    show_recommendations()