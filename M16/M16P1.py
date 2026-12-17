"""Employee bonus calculator using native macOS input and result dialogs."""

import math
import subprocess
import sys


_CANCELLED = "M16P1_CANCELLED:"


def _is_macos():
    return sys.platform == "darwin"


def calculate_bonus(salary, rate):
    """Return the bonus for a finite, non-negative salary and rate."""
    if not math.isfinite(salary) or salary < 0:
        raise ValueError("Salary must be a finite, non-negative number.")
    if not math.isfinite(rate) or rate < 0:
        raise ValueError("Bonus rate must be a finite, non-negative number.")

    bonus = salary * rate
    if not math.isfinite(bonus):
        raise ValueError("The bonus is too large to calculate.")
    return bonus


def _applescript_string(value):
    """Encode text as a safe AppleScript string expression."""
    lines = value.split("\n")
    expressions = []
    for line in lines:
        escaped = line.replace("\\", "\\\\").replace('"', '\\"')
        expressions.append(f'"{escaped}"')
    return " & return & ".join(expressions)


def _run_osascript(script):
    """Run a native macOS dialog script and return its text output."""
    if not _is_macos():
        raise RuntimeError("This calculator's native dialogs require macOS.")

    try:
        result = subprocess.run(
            ["/usr/bin/osascript", "-e", script],
            check=True,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError as error:
        raise RuntimeError("/usr/bin/osascript was not found on this Mac.") from error
    except subprocess.CalledProcessError as error:
        detail = error.stderr.strip() or "AppleScript dialog failed."
        raise RuntimeError(detail) from error

    return result.stdout.rstrip("\r\n")


def _ask(prompt):
    """Show a native text-entry dialog; return None if the user cancels."""
    script = f"""
try
    set enteredText to text returned of (display dialog {_applescript_string(prompt)} default answer "" with title "Employee Bonus Calculator" buttons {{"Cancel", "Continue"}} default button "Continue" cancel button "Cancel")
    return "VALUE:" & enteredText
on error number -128
    return "{_CANCELLED}"
end try
"""
    response = _run_osascript(script)
    if response == _CANCELLED:
        return None
    if not response.startswith("VALUE:"):
        raise RuntimeError("The native input dialog returned an unexpected response.")
    return response[len("VALUE:"):]


def _show_message(title, message):
    """Display a native macOS message dialog."""
    script = (
        f'display dialog {_applescript_string(message)} '
        f'with title {_applescript_string(title)} buttons {{"OK"}} '
        'default button "OK"'
    )
    _run_osascript(script)


def _prompt_name():
    while True:
        name = _ask("Enter employee name:")
        if name is None:
            return None
        name = name.strip()
        if name:
            return name
        _show_message("Input Error", "Please enter an employee name.")


def _prompt_number(prompt, error_message, allow_percent=False):
    while True:
        text = _ask(prompt)
        if text is None:
            return None

        text = text.strip()
        is_percentage = allow_percent and text.endswith("%")
        if is_percentage:
            text = text[:-1].strip()

        try:
            number = float(text)
            if not math.isfinite(number) or number < 0:
                raise ValueError
            if is_percentage:
                number /= 100
            return number
        except ValueError:
            _show_message("Input Error", error_message)


def main():
    """Collect calculator inputs and display the bonus in native dialogs."""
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

    _show_message(
        "Bonus Result",
        f"Employee: {name}\n"
        f"Salary: ${salary:,.2f}\n"
        f"Rate: {rate:.2%}\n"
        f"Bonus: ${bonus:,.2f}",
    )


if __name__ == "__main__":
    main()
