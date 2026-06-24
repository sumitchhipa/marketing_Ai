class GoogleAdsConnector:

    def __init__(self):

        self.platform = "Google Ads"


    def get_campaigns(self):

        campaigns = [

            {

                "platform": self.platform,

                "campaign_name": "Summer Sale",

                "status": "ACTIVE",

                "spend": 500,

                "ctr": 1.2,

                "cpc": 0.45,

                "impressions": 20000,

                "clicks": 240,

                "conversions": 25,

                "roas": 3.5

            },

            {

                "platform": self.platform,

                "campaign_name": "Shoes Campaign",

                "status": "ACTIVE",

                "spend": 800,

                "ctr": 0.3,

                "cpc": 1.5,

                "impressions": 50000,

                "clicks": 150,

                "conversions": 2,

                "roas": 0.8

            }

        ]

        return campaigns