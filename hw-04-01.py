def total_salary(path):
    total = 0
    count = 0
    try:
        with open(path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                name, salary_str = line.split(',')
                total += int(salary_str)
                count += 1
        if count == 0:
            return 0, 0
        average = total / count
        return total, average
    except FileNotFoundError:
        print(f"File {path} not found.")
        return 0, 0
    except ValueError as e:
        print(f"Parsing error: {e}")
        return 0, 0
    except Exception as e:
        print(f"Unexpected error: {e}")
        return 0, 0


total, average = total_salary("salaries.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
