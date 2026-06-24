from datetime import datetime


LOG_FILE = "reports/system.log"


def log_event(message):

    timestamp = datetime.now().strftime(

        "%Y-%m-%d %H:%M:%S"

    )

    log_message = (

        f"[{timestamp}] "

        f"{message}"

    )


    with open(

        LOG_FILE,

        "a",

        encoding="utf-8"

    ) as file:

        file.write(

            log_message + "\n"

        )


    print(

        f"LOG : {message}"

    )

