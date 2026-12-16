"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable, copy-paste cold email formula (subject variants,
personalized opener, one clear call to action, and a day-3 follow-up) to
/output/entry.txt for any product.
"""

import os

FORMULA = (
    "COLD EMAIL FORMULA — fill every [bracket], pick one subject, send.\n"
    "\n"
    "SUBJECT (pick 1)\n"
    "1. [FirstName], quick idea for [Company]'s [pain metric]\n"
    "2. Saw [trigger event] at [Company] — worth a look?\n"
    "3. How [similar company] cut [pain] by [result]\n"
    "4. [FirstName], [specific outcome] in 15 minutes?\n"
    "\n"
    "EMAIL\n"
    "Hi [FirstName] — saw [Company] [specific trigger: hiring for X / "
    "launched Y / expanding into Z]. Teams at that stage usually hit "
    "[pain] first, and it quietly costs [time/money/risk].\n"
    "We help [role/team] [achieve outcome] without [usual trade-off]. "
    "[Proof: similar company] got [measurable result] in [timeframe].\n"
    "Worth a 15-minute look this week? Reply \"yes\" and I'll send two "
    "times that suit you.\n"
    "— [YourName], [Product]\n"
    "\n"
    "FOLLOW-UP (send day 3, same thread)\n"
    "Hi [FirstName], floating this up with one proof point: [similar company] saw [result]. If [pain] "
    "isn't a priority, reply \"later\" and I'll close the loop. If it is, "
    "the 15-minute look still stands — just reply \"yes.\"\n"
    "— [YourName]"
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 1000 characters, not only
    # white space, so refuse to write anything that would fail it.
    if not FORMULA.strip() or not 1 <= len(FORMULA) <= 1000:
        raise ValueError(
            f"formula must be 1-1000 characters, got {len(FORMULA)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
