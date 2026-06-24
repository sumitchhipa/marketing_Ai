class MetaAdsConnector:

    def __init__(self):

        self.platform = "Meta Ads"


    def get_campaigns(self):

        campaigns = [

            {

                "platform": self.platform,

                "campaign_name": "Winter Offer",

                "status": "ACTIVE",

                "spend": 600,

                "ctr": 2.5,

                "cpc": 0.30,

                "impressions": 15000,

                "clicks": 375,

                "conversions": 40,

                "roas": 4.8

            }

        ]

        return campaigns