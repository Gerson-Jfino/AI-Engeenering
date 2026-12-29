from pathlib import Path
folder = Path('documentss')

expected_files = [
    'policy.txt',
    'handbook.txt',
    'report.txt'
]

valid = 0
empty = 0
missing = 0

print('========== DOCUMENT REPORT ==========')
if folder.is_dir():
    for file_name in expected_files:
        file = folder / file_name
        if file.is_file():
            content = file.read_text(encoding='utf-8')
            if content.strip():
                print(f"{file_name}: valid")
                valid += 1
            else:
                print(f"{file_name}: empty")
                empty += 1
        else:
            print(f"{file_name}: missing")
            missing += 1
else:
    print('Invalid Directory')
    exit()

print("========== SUMMARY ==========")
print(f"Total documents: {valid + empty + missing}")
print(f"Valid documents: {valid}")
print(f"Empty documents: {empty}")
print(f"Missing documents: {missing}")


