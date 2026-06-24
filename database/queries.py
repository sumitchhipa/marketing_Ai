from database.connection import get_connection


def insert_campaign(
        platform,
        campaign_name,
        status):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """

        INSERT INTO campaigns

        (

        platform,

        campaign_name,

        status

        )

        VALUES

        (?, ?, ?)

        """,

        (

            platform,

            campaign_name,

            status

        )

    )

    campaign_id = cursor.lastrowid

    conn.commit()

    conn.close()

    return campaign_id


def insert_performance(

        campaign_id,

        spend,

        ctr,

        cpc,

        impressions,

        clicks,

        conversions,

        roas

):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """

        INSERT INTO performance

        (

        campaign_id,

        spend,

        ctr,

        cpc,

        impressions,

        clicks,

        conversions,

        roas

        )

        VALUES

        (?, ?, ?, ?, ?, ?, ?, ?)

        """,

        (

            campaign_id,

            spend,

            ctr,

            cpc,

            impressions,

            clicks,

            conversions,

            roas

        )

    )

    conn.commit()

    conn.close()


def insert_recommendation(

        campaign_id,

        recommendation,

        priority

):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """

        INSERT INTO recommendations

        (

        campaign_id,

        recommendation,

        priority

        )

        VALUES

        (?, ?, ?)

        """,

        (

            campaign_id,

            recommendation,

            priority

        )

    )

    conn.commit()

    conn.close()


def insert_action(

        campaign_id,

        action,

        reason,

        status

):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """

        INSERT INTO actions

        (

        campaign_id,

        action,

        reason,

        status

        )

        VALUES

        (?, ?, ?, ?)

        """,

        (

            campaign_id,

            action,

            reason,

            status

        )

    )

    conn.commit()

    conn.close()

