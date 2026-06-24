class ActionService:


    def execute(

            self,

            actions,

            campaign

    ):


        for action in actions:


            if (

                    action["action"]

                    ==

                    "PAUSE_CAMPAIGN"

            ):

                print(

                    "\nACTION EXECUTED"

                )

                print(

                    f"{campaign['campaign_name']} paused successfully."

                )


            elif (

                    action["action"]

                    ==

                    "INCREASE_BUDGET"

            ):

                print(

                    "\nACTION EXECUTED"

                )

                print(

                    f"{campaign['campaign_name']} budget increased."

                )


            elif (

                    action["action"]

                    ==

                    "REFRESH_CREATIVES"

            ):

                print(

                    "\nACTION EXECUTED"

                )

                print(

                    f"{campaign['campaign_name']} creatives refreshed."

                )


            else:

                print(

                    "\nNO ACTION REQUIRED"

                )

