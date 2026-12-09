# Soal 1: Sistem Pengolahan Nilai Mahasiswa
# Python 3.8+, tanpa library eksternal.

# [npm, name, assignment, midterm, final_exam, attendance]
students = [
    ["2531001", "Andi", 80, 75, 88, 14],
    ["2531002", "Siti", 90, 85, 92, 13],
    ["2531003", "Budi", 70, 60, 55, 12],
    ["2531004", "Rina", 85, 78, 80, 9],
    ["2531005", "Dewi", 60, 50, 40, 14],
    ["2531006", "Yoga", 75, 82, 70, 11],
]
grade_names = ["A", "A-", "B+", "B", "B-", "C+", "C", "D", "E"]
grade_limits = [85, 80, 75, 70, 65, 60, 55, 45, 0]
grade_count = [0] * len(grade_names)

MIN_ATTENDANCE = 11  # di bawah 75% dari 14 pertemuan
MAX_ATTENDANCE = 14


def read_int(prompt, low, high):
    """Ulangi sampai user mengetik angka bulat di antara low dan high."""
    while True:
        text = input(prompt).strip()
        if not text.lstrip("-").isdigit():
            print("Input harus berupa angka.")
            continue
        value = int(text)
        if value < low or value > high:
            print("Angka harus antara", low, "dan", high)
            continue
        return value


def read_text(prompt):
    """Ulangi sampai teks tidak kosong."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Tidak boleh kosong.")


def find_student(npm):
    """Kembalikan baris mahasiswa atau None."""
    for row in students:
        if row[0] == npm:
            return row
    return None


def calculate_final(row):
    return round(0.2 * row[2] + 0.3 * row[3] + 0.5 * row[4], 2)


def get_grade(row):
    """Syarat kehadiran dicek lebih dulu, baru huruf mutu dari nilai."""
    if row[5] < MIN_ATTENDANCE:
        return "E"
    score = calculate_final(row)
    for i in range(len(grade_names)):
        if score >= grade_limits[i]:
            return grade_names[i]
    return "E"


def is_pass(grade):
    return grade_names.index(grade) <= grade_names.index("C")


def show_row(row):
    grade = get_grade(row)
    note = "E (kehadiran)" if row[5] < MIN_ATTENDANCE else ""
    status = "LULUS" if is_pass(grade) else "TIDAK LULUS"
    print(f"{row[0]:<9}{row[1]:<8}{row[2]:>6}{row[3]:>5}{row[4]:>5}{row[5]:>6}"
          f"{calculate_final(row):>8.2f}  {grade:<5}{note:<15}{status}")


def show_header():
    print(f"{'NPM':<9}{'Nama':<8}{'Tugas':>6}{'UTS':>5}{'UAS':>5}{'Hadir':>6}"
          f"{'NA':>8}  {'Hrf':<5}{'Ket':<15}{'Status'}")


def show_students():
    if not students:
        print("Belum ada data mahasiswa.")
        return
    show_header()
    for row in students:
        show_row(row)


def add_student():
    while True:
        npm = input("NPM (7 digit): ").strip()
        if len(npm) != 7 or not npm.isdigit():
            print("NPM harus 7 digit angka.")
            continue
        if find_student(npm) is not None:
            print("NPM sudah terdaftar.")
            continue
        break
    name = read_text("Nama: ")
    assignment = read_int("Nilai tugas (0-100): ", 0, 100)
    midterm = read_int("Nilai UTS (0-100): ", 0, 100)
    final_exam = read_int("Nilai UAS (0-100): ", 0, 100)
    attendance = read_int("Hadir (0-14): ", 0, MAX_ATTENDANCE)
    students.append([npm, name, assignment, midterm, final_exam, attendance])
    print("Mahasiswa ditambahkan.")
    show_header()
    show_row(students[-1])


def edit_student():
    row = find_student(input("NPM mahasiswa: ").strip())
    if row is None:
        print("Mahasiswa tidak ditemukan.")
        return
    print("1 Tugas | 2 UTS | 3 UAS | 4 Hadir | 0 Batal")
    choice = read_int("Pilih komponen: ", 0, 4)
    if choice == 0:
        return
    high = MAX_ATTENDANCE if choice == 4 else 100
    row[choice + 1] = read_int("Nilai baru: ", 0, high)
    show_header()
    show_row(row)


def search_student():
    keyword = input("Kata kunci (NPM / nama): ").strip().lower()
    found = 0
    for row in students:
        if keyword in row[0] or keyword in row[1].lower():
            if found == 0:
                show_header()
            show_row(row)
            found += 1
    if found == 0:
        print("Tidak ada yang cocok.")


def count_grades():
    """Hitung ulang grade_count dari data terbaru."""
    for i in range(len(grade_count)):
        grade_count[i] = 0
    for row in students:
        grade_count[grade_names.index(get_grade(row))] += 1


def show_statistics():
    if not students:
        print("Belum ada data mahasiswa.")
        return
    count_grades()
    total = 0
    best = worst = students[0]
    passed = 0
    for row in students:
        score = calculate_final(row)
        total += score
        if score > calculate_final(best):
            best = row
        if score < calculate_final(worst):
            worst = row
        if is_pass(get_grade(row)):
            passed += 1
    print("Jumlah mahasiswa :", len(students))
    print(f"Rata-rata kelas  : {total / len(students):.2f}")
    print(f"Tertinggi        : {best[1]} ({calculate_final(best):.2f})")
    print(f"Terendah         : {worst[1]} ({calculate_final(worst):.2f})")
    print("Lulus            :", passed)
    print("Tidak lulus      :", len(students) - passed)
    dist = ""
    for i in range(len(grade_names)):
        if grade_count[i] > 0:
            dist += f"{grade_names[i]}={grade_count[i]} "
    print("Distribusi       :", dist.strip())


def show_top3():
    """Cari nilai tertinggi berulang kali, tanpa sort()."""
    taken = []
    print("PERINGKAT 3 BESAR")
    for rank in range(1, 4):
        best = None
        for row in students:
            if row[5] < MIN_ATTENDANCE or row in taken:
                continue  # E karena kehadiran tidak ikut peringkat
            if best is None or calculate_final(row) > calculate_final(best):
                best = row
        if best is None:
            break
        taken.append(best)
        print(f"{rank}. {best[1]} {calculate_final(best):.2f}")
    if not taken:
        print("Belum ada mahasiswa yang memenuhi syarat.")


def main():
    while True:
        print("\n=== SISTEM NILAI MAHASISWA ===")
        print("1 Lihat daftar nilai\n2 Tambah mahasiswa\n3 Ubah nilai mahasiswa")
        print("4 Cari mahasiswa\n5 Statistik kelas\n6 Peringkat 3 besar\n0 Keluar")
        choice = read_int("Pilih menu: ", 0, 6)
        if choice == 0:
            print("Terima kasih.")
            break
        elif choice == 1:
            show_students()
        elif choice == 2:
            add_student()
        elif choice == 3:
            edit_student()
        elif choice == 4:
            search_student()
        elif choice == 5:
            show_statistics()
        else:
            show_top3()


main()
