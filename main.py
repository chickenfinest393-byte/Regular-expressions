import csv
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / 'phonebook_raw.csv'
OUTPUT_FILE = BASE_DIR / 'phonebook.csv'
PHONE_PATTERN = re.compile(
    r'(\+7|8)?\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*'
    r'(\d{2})[\s-]*(\d{2})(?:\s*\(?доб\.?\s*(\d+)\)?)?'
)


def read_contacts(file_path):
    """Read contacts from a CSV file."""
    with open(file_path, encoding='utf-8') as file:
        rows = csv.reader(file, delimiter=',')
        return list(rows)


def write_contacts(file_path, contacts):
    """Write contacts to a CSV file."""
    with open(file_path, 'w', encoding='utf-8', newline='') as file:
        datawriter = csv.writer(file, delimiter=',')
        datawriter.writerows(contacts)


def normalize_full_name(contact):
    """Split full name into lastname, firstname and surname."""
    full_name = ' '.join(contact[:3]).split()
    contact[:3] = full_name[:3] + [''] * (3 - len(full_name[:3]))
    return contact


def normalize_phone(phone):
    """Normalize phone number to the required format."""
    if not phone:
        return ''

    def replace_phone(match):
        code, first_part, second_part, third_part = match.group(2, 3, 4, 5)
        extension = match.group(6)
        result = f'+7({code}){first_part}-{second_part}-{third_part}'

        if extension:
            result = f'{result} доб.{extension}'

        return result

    return PHONE_PATTERN.sub(replace_phone, phone)


def normalize_contact(contact):
    """Normalize one contact row."""
    contact = contact + [''] * (7 - len(contact))
    contact = normalize_full_name(contact)
    contact[5] = normalize_phone(contact[5])
    return contact


def merge_contacts(contacts):
    """Merge duplicate contacts by lastname and firstname."""
    header = contacts[0]
    merged_contacts = {}

    for contact in contacts[1:]:
        normalized_contact = normalize_contact(contact)
        contact_key = tuple(normalized_contact[:2])

        if contact_key not in merged_contacts:
            merged_contacts[contact_key] = normalized_contact
            continue

        saved_contact = merged_contacts[contact_key]

        for index, value in enumerate(normalized_contact):
            if value and not saved_contact[index]:
                saved_contact[index] = value

    return [header] + list(merged_contacts.values())


def main():
    """Read, normalize, merge and save contacts."""
    contacts = read_contacts(INPUT_FILE)
    merged_contacts = merge_contacts(contacts)
    write_contacts(OUTPUT_FILE, merged_contacts)


if __name__ == '__main__':
    main()
