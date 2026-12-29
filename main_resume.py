from pathlib import Path

def check_document(file_path):
    if file_path.is_file():
        content = file_path.read_text(encoding='utf-8')
        if content.strip():
            return 'valid'
        else:
            return 'empty'
    else:
        return 'missing'

def generate_report(expected_files, folder):
    results = {
        "valid": 0,
        "empty": 0,
        "missing": 0
    }
    for file_name in expected_files:
        file = folder / file_name
        file_status = check_document(file)
        results[file_status] += 1

    return results

def print_summry(reports):
    print(f"Total documents: {sum(reports.values())}")
    for key, value in reports.items():
        print(f"{key} documents: {value}")    

folder = Path('documents')

expected_files = [
    'policy.txt',
    'handbook.txt',
    'report.txt'
]
if not folder.is_dir():
    print(f"Invalid directory: {folder}")
    raise SystemExit(1)

print('========== DOCUMENT REPORT ==========')
for file_name in expected_files:
    file = folder / file_name
    file_status = check_document(file)
    if file_status == 'valid':
        print(f"{file_name} is valid")
    elif file_status == 'empty':
        print(f"{file_name} is empty")
    elif file_status == 'missing':
        print(f"{file_name} is missing")
reports = generate_report(expected_files, folder)
print("========== SUMMARY ==========")
# print(f"Total documents: {sum(reports.values())}")
# print(f"Valid documents: {reports['valid']}")
# print(f"Empty documents: {reports['empty']}")
# print(f"Missing documents: {reports['missing']}")
print_summry(reports)

