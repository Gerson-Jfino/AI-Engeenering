from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
def check_document(file_path):
    try:    
        content = file_path.read_text(encoding='utf-8')
        if content.strip():
            return 'valid'
        else:
            return 'empty'
    except IsADirectoryError:
        return 'invalid'
    except FileNotFoundError:
        return 'missing'
    except (PermissionError, UnicodeDecodeError):
        return 'unreadable'

def generate_report(expected_files, status):
    results = {
        "valid": 0,
        "empty": 0,
        "missing": 0,
        "unreadable": 0,
        "invalid": 0
    }
    for file_name in expected_files:
        file_status = status[file_name]
        results[file_status] += 1

    return results

def print_summary(reports):
    print(f"Total documents: {sum(reports.values())}")
    for key, value in reports.items():
        print(f"{key} documents: {value}") 

def main():
    folder = BASE_DIR / 'documents'
    expected_files= [
            'policy.txt',
            'handbook.txt',
            'report.txt',
            'subfolder',
            'nonexistent.txt'

    ]   
    if not folder.is_dir():
        print(f"Invalid directory: {folder}")
        raise SystemExit(1)
    print('========== DOCUMENT REPORT ==========')
    status = {}

    for file_name in expected_files:
        file = folder / file_name
        file_status = check_document(file)
        status[file_name] = file_status
        print(f"{file_name} is {file_status}")
    reports = generate_report(expected_files, status)
    print("========== SUMMARY ==========")
    print_summary(reports)

if __name__ == '__main__':
    main()

