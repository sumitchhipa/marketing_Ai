from database.connection import get_connection

from database.queries import insert_campaign


def campaign_exists(

        platform,

        campaign_name

):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """

        SELECT id

        FROM campaigns

        WHERE

        platform = ?

        AND

        campaign_name = ?

        """,

        (

            platform,

            campaign_name

        )

    )

    row = cursor.fetchone()

    conn.close()

    return row



def sync_campaign(

        campaign

):

    existing = campaign_exists(

        campaign["platform"],

        campaign["campaign_name"]

    )

    if existing:

        print(

            f"{campaign['campaign_name']} already exists"

        )

        return existing["id"]

    else:

        campaign_id = insert_campaign(

            platform=campaign["platform"],

            campaign_name=campaign["campaign_name"],

            status=campaign["status"]

        )

        print(

            f"{campaign['campaign_name']} inserted"

        )

        return campaign_id