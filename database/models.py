from database.connection import get_connection


def create_tables():

    conn = get_connection()

    cursor = conn.cursor()

    # Campaigns Table

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS campaigns(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        platform TEXT NOT NULL,

        campaign_name TEXT NOT NULL,

        status TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )

    """)

    # Performance Table

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS performance(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        campaign_id INTEGER,

        spend REAL,

        ctr REAL,

        cpc REAL,

        impressions INTEGER,

        clicks INTEGER,

        conversions INTEGER,

        roas REAL,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY(campaign_id)

        REFERENCES campaigns(id)

    )

    """)

    # Recommendations Table

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS recommendations(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        campaign_id INTEGER,

        recommendation TEXT,

        priority TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY(campaign_id)

        REFERENCES campaigns(id)

    )

    """)

    # Actions Table

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS actions(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        campaign_id INTEGER,

        action TEXT,

        reason TEXT,

        status TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY(campaign_id)

        REFERENCES campaigns(id)

    )

    """)

    conn.commit()

    conn.close()

    print("✅ Tables created successfully")
