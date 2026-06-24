class DecisionEngine:

    def decide(

            self,

            campaign,

            issues

    ):

        actions = []


        # Rule 1

        if (

                campaign["roas"] < 1

                and

                campaign["spend"] > 700

        ):

            actions.append(

                {

                    "action":

                    "PAUSE_CAMPAIGN",

                    "reason":

                    "Poor ROAS and High Spend"

                }

            )


        # Rule 2

        elif campaign["roas"] > 5:

            actions.append(

                {

                    "action":

                    "INCREASE_BUDGET",

                    "reason":

                    "Campaign performing well"

                }

            )


        # Rule 3

        elif "Low CTR" in issues:

            actions.append(

                {

                    "action":

                    "REFRESH_CREATIVES",

                    "reason":

                    "CTR is too low"

                }

            )


        else:

            actions.append(

                {

                    "action":

                    "NO_ACTION",

                    "reason":

                    "Campaign healthy"

                }

            )


        return actions