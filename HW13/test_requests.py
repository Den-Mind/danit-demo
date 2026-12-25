import json
import requests




BASE_URL = "http://127.0.0.1:5000"
RESULTS_FILE = "results.txt"



def format_step(step_num: int, title: str, method: str, url: str, response: requests.Response) -> str:
    try:
        body_pretty = json.dumps(response.json(), ensure_ascii=False, indent=2)
    except ValueError:
        body_pretty = response.text

    return (
        f"=== STEP {step_num}: {title} ===\n"
        f"{method} {url} -> Status: {response.status_code}\n"
        f"{body_pretty}\n\n"
    )



def main() -> None:
    log_entries: list[str] = []
    created_ids: list[int] = []

    # 1.Выводит всех существующих студентов (GET)
    r1 = requests.get(f"{BASE_URL}/students", timeout=5)
    log_entries.append(format_step(1, "Get all existing students", "GET", f"{BASE_URL}/students", r1))

    # 2.Создает троих студентов (POST)
    new_students_payload = [
        {"first_name": "Кек", "last_name": "Кекович", "age": 19},
        {"first_name": "Ян", "last_name": "Яновский", "age": 20},
        {"first_name": "Кто", "last_name": "Ктотовский", "age": 18},
    ]
    for idx, payload in enumerate(new_students_payload, start=1):
        r_post = requests.post(f"{BASE_URL}/students", json=payload, timeout=5)
        log_entries.append(
            format_step(2, f"Create student #{idx}", "POST", f"{BASE_URL}/students", r_post)
        )
        if r_post.status_code == 201 and "id" in r_post.json():
            created_ids.append(r_post.json()["id"])

    second_id = created_ids[1] if len(created_ids) >= 2 else 2
    third_id = created_ids[2] if len(created_ids) >= 3 else 3
    first_id = created_ids[0] if len(created_ids) >= 1 else 1

    # 3.Выводит информацию обо всех студентах (GET)
    r3 = requests.get(f"{BASE_URL}/students", timeout=5)
    log_entries.append(
        format_step(3, "Get info about all existing students", "GET", f"{BASE_URL}/students", r3)
    )

    # 4.Обновляет возраст 2 студента (PATCH)
    r4 = requests.patch(f"{BASE_URL}/students/{second_id}", json={"age": 21}, timeout=5)
    log_entries.append(
        format_step(4, "Patch student age", "PATCH", f"{BASE_URL}/students/{second_id}", r4)
    )

    # 5.Выводит информацию об втором студенте (GET)
    r5 = requests.get(f"{BASE_URL}/students/{second_id}", timeout=5)
    log_entries.append(
        format_step(5, "Get info about 2nd student", "GET", f"{BASE_URL}/students/{second_id}", r5)
    )

    # 6.Обновляет имя ,фамилию и возраст 3 студента (PUT)
    put_payload = {"first_name": "Еще", "last_name": "Ещевевич", "age": 22}
    r6 = requests.put(f"{BASE_URL}/students/{third_id}", json=put_payload, timeout=5)
    log_entries.append(
        format_step(
            6,
            "Update name, lastname ,and age 3rd student",
            "PUT",
            f"{BASE_URL}/students/{third_id}",
            r6,
        )
    )

    # 7.Выаодит инфомацию об 3 студенете (GET)
    r7 = requests.get(f"{BASE_URL}/students/{third_id}", timeout=5)
    log_entries.append(
        format_step(7, "Get info about 3rd student", "GET", f"{BASE_URL}/students/{third_id}", r7)
    )

    # 8.Выводит всех существующих студентов (GET)
    r8 = requests.get(f"{BASE_URL}/students", timeout=5)
    log_entries.append(
        format_step(8, "Get info about all existing students", "GET", f"{BASE_URL}/students", r8)
    )

    # 9.Удаляет первого студента (DELETE)
    r9 = requests.delete(f"{BASE_URL}/students/{first_id}", timeout=5)
    log_entries.append(
        format_step(9, "Delete 1st student", "DELETE", f"{BASE_URL}/students/{first_id}", r9)
    )

    # 10.Выводит всех существующих студентов (GET)
    r10 = requests.get(f"{BASE_URL}/students", timeout=5)
    log_entries.append(
        format_step(10, "Get info about all existing students", "GET", f"{BASE_URL}/students", r10)
    )

    full_output = "".join(log_entries)
    print(full_output)

    with open(RESULTS_FILE, mode="w", encoding="utf-8") as f:
        f.write(full_output)


if __name__ == "__main__":
    main()