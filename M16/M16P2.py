"""Employee bonus calculator with native macOS dialogs and result logging."""

from datetime import datetime
from pathlib import Path

from M16P1 import (
    _prompt_name,
    _prompt_number,
    _show_message,
    calculate_bonus,
)


RESULTS_FILE = Path(__file__).resolve().with_name("bonus_results.txt")


def _save_to_file(name, salary, rate, bonus, results_file=RESULTS_FILE):
    """Append one timestamped calculation to the results file."""
    timestamp = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
    line = (
        f"{timestamp} | "
        f"Employee: {name} | "
        f"Salary: ${salary:,.2f} | "
        f"Rate: {rate:.2%} | "
        f"Bonus: ${bonus:,.2f}\n"
    )
    with results_file.open("a", encoding="utf-8") as results:
        results.write(line)


def main():
    """Collect inputs, show the calculation, and append it to the log."""
    name = _prompt_name()
    if name is None:
        return

    salary = _prompt_number(
        "Enter annual salary in dollars:",
        "Enter a finite, non-negative salary.",
    )
    if salary is None:
        return

    rate = _prompt_number(
        "Enter bonus rate (for example 0.10 or 10%):",
        "Enter a finite, non-negative rate such as 0.10 or 10%.",
        allow_percent=True,
    )
    if rate is None:
        return

    try:
        bonus = calculate_bonus(salary, rate)
    except ValueError as error:
        _show_message("Input Error", str(error))
        return

    result = (
        f"Employee: {name}\n"
        f"Salary: ${salary:,.2f}\n"
        f"Rate: {rate:.2%}\n"
        f"Bonus: ${bonus:,.2f}"
    )
    print(result)

    try:
        _save_to_file(name, salary, rate, bonus)
    except OSError as error:
        _show_message(
            "Could Not Save Result",
            f"{error}\n\nCalculation:\n{result}",
        )
        return

    _show_message(
        "Bonus Result",
        f"{result}\n\nSaved to:\n{RESULTS_FILE}",
    )


if __name__ == "__main__":
    main()
