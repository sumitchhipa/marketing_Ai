class GoogleAdsConnector:


    def get_campaigns(self):

        return [

            {
                "platform":
                "Google Ads",

                "campaign_name":
                "Summer Sale",

                "status":
                "ACTIVE",

                "spend":
                500,

                "ctr":
                1.2,

                "cpc":
                0.45,

                "impressions":
                20000,

                "clicks":
                240,

                "conversions":
                25,

                "roas":
                3.5
            }

        ]


    def pause_campaign(

            self,

            campaign_name

    ):

        print(

            f"Google Ads API : "

            f"{campaign_name} paused"

        )


    def increase_budget(

            self,

            campaign_name

    ):

        print(

            f"Google Ads API : "

            f"{campaign_name} budget increased"

        )


    def refresh_creatives(

            self,

            campaign_name

    ):

        print(

            f"Google Ads API : "

            f"{campaign_name} creatives refreshed"

        )

