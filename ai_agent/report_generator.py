class ReportGenerator:

    def generate_report(

            self,

            campaign,

            result

    ):

        report = []

        report.append("=" * 50)

        report.append("CAMPAIGN REPORT")

        report.append("=" * 50)

        report.append(

            f"Campaign : "

            f"{campaign['campaign_name']}"

        )

        report.append(

            f"Platform : "

            f"{campaign['platform']}"

        )

        report.append("")

        report.append("METRICS")

        report.append("-" * 20)

        report.append(

            f"Spend : "

            f"${campaign['spend']}"

        )

        report.append(

            f"CTR : "

            f"{campaign['ctr']} %"

        )

        report.append(

            f"CPC : "

            f"${campaign['cpc']}"

        )

        report.append(

            f"Impressions : "

            f"{campaign['impressions']}"

        )

        report.append(

            f"Clicks : "

            f"{campaign['clicks']}"

        )

        report.append(

            f"Conversions : "

            f"{campaign['conversions']}"

        )

        report.append(

            f"ROAS : "

            f"{campaign['roas']}"

        )

        report.append("")

        report.append("ISSUES")

        report.append("-" * 20)

        if result["issues"]:

            for issue in result["issues"]:

                report.append(

                    f"❌ {issue}"

                )

        else:

            report.append(

                "✅ No Issues"

            )

        report.append("")

        report.append("RECOMMENDATIONS")

        report.append("-" * 20)

        if result["recommendations"]:

            for rec in result["recommendations"]:

                report.append(

                    f"✔ {rec}"

                )

        else:

            report.append(

                "No Recommendations"

            )

        report.append("")

        report.append("AI ANALYSIS")

        report.append("-" * 20)

        report.append(

            result["ai_analysis"]

        )

        report.append("")

        report.append(

            f"PRIORITY : "

            f"{result['priority']}"

        )

        report.append("=" * 50)

        return "\n".join(report)


    def save_report(

            self,

            campaign_name,

            report

    ):

        file_name = (

            campaign_name

            .replace(" ", "_")

            + ".txt"

        )

        path = (

            f"reports/{file_name}"

        )


        with open(

                path,

                "w",

                encoding="utf-8"

        ) as file:

            file.write(report)


        return path