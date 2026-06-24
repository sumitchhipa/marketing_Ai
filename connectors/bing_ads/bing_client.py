class BingAdsConnector:

    def __init__(self):

        self.platform = "Bing Ads"


    def get_campaigns(self):

        campaigns = [

            {

                "platform": self.platform,

                "campaign_name": "Electronics",

                "status": "ACTIVE",

                "spend": 300,

                "ctr": 1.8,

                "cpc": 0.70,

                "impressions": 12000,

                "clicks": 216,

                "conversions": 18,

                "roas": 2.9

            }

        ]

        return campaigns