import pandas as pd
import database_config as dbc

def get_trusted_emails() -> list[str]:
    """
    Prompts the user to input trusted email addresses from the console
    and returns them as a normalized list.
    """
    print("=== Trusted Email Setup ===")
    print("Enter trusted email addresses one by one. Type 'done' when finished.\n")

    trusted_list: list[str] = []

    while True:
        email = input("Enter a trusted email address (or type 'done'): ").strip()

        if email.lower() == "done":
            break

        if not email:
            print("Email cannot be empty. Please try again.")
            continue

        cleaned_email = email.lower()
        if cleaned_email not in trusted_list:
            trusted_list.append(cleaned_email)
            print(f" -> Added '{cleaned_email}' to trusted list.")

    print(f"\n[Info] Successfully registered {len(trusted_list)} trusted email(s).")
    return trusted_list


def build_email_database(trusted_emails: list[str] | None = None) -> pd.DataFrame:
    """
    Initializes a pandas DataFrame containing emails and their status
    ('whitelist' or 'blacklist').
    """
    records = []
    if trusted_emails:
        for email in trusted_emails:
            cleaned = email.strip().lower()
            if cleaned:
                records.append({"email": cleaned, "status": "whitelist"})

    df = pd.DataFrame(records, columns=["email", "status"]).drop_duplicates(
        subset=["email"], keep="last"
    ).reset_index(drop=True)
    return df


def email_security_checker(email_to_check: str, p: str = "senders.csv") -> bool:
    """
    Checks `email_to_check` against the pandas DataFrame `db`.
    - If present, checks whether its status is 'whitelist'.
    - If absent, prompts the user whether they trust the email, records it as
      'whitelist' or 'blacklist' in `db`, and returns True/False accordingly.
    """
    if not email_to_check or not email_to_check.strip():
        return False

    db = dbc.import_database()

    cleaned_email = email_to_check.strip().lower()
    matches = db.loc[db["Email"] == cleaned_email, "List"]
    alias = cleaned_email.split(sep="@")[0]

    if not matches.empty:
        status = matches.iloc[0]
        return status == "white"

    # Email is not in the database; ask the user if they trust it
    while True:
        print(f"[ERROR]: '{cleaned_email}' is not in the database.")
        response = (
            input(
                f"[INPUT]: Do you trust this email? (y/n): "
            )
            .strip()
            .lower()
        )
        if response in ("y", "yes"):
            status = "white"
            break
        if response in ("n", "no"):
            status = "black"
            break
        print("Please enter 'y' (yes) or 'n' (no).")

    entry = [alias,"",cleaned_email,status]
    db.loc[len(db)] = entry
    dbc.export_database(db)
    return status == "white"


def main() -> None:
    trusted_emails = get_trusted_emails()
    email_db = build_email_database(trusted_emails)

    print("\nYou can now check incoming emails.")
    print("----------------------------------------")

    while True:
        email_input = input(
            "Enter an email address to check (Type 'exit' to quit): "
        ).strip()

        if email_input.lower() == "exit":
            print("\nExiting email checker. Goodbye!")
            break

        if not email_input:
            continue

        is_allowed = email_security_checker(email_input, email_db)
        if is_allowed:
            print(f" [SAFE] '{email_input}' is WHITELISTED.\n")
        else:
            print(f" [BLOCKED] '{email_input}' is BLACKLISTED / NOT TRUSTED.\n")


if __name__ == "__main__":
    main()