class Analyzer:

    def analyze(self, campaign):

        issues = []

        if campaign["ctr"] < 0.5:

            issues.append(

                "Low CTR"

            )

        if campaign["spend"] > 700:

            issues.append(

                "High Spend"

            )

        if campaign["conversions"] < 5:

            issues.append(

                "Low Conversions"

            )

        if campaign["roas"] < 1:

            issues.append(

                "Poor ROAS"

            )

        return issues