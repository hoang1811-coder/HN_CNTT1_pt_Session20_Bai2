""" 
Lỗi :
    + IndexError:** Tuple của SofM chỉ có 2 phần tử `("SofM", 150)` nhưng code truy cập `p[2]` nên vượt phạm vi chỉ mục.
    + ValueError:** Dữ liệu MMR của Optimus là `"N/A"` nên `int("N/A")` không thể chuyển thành số nguyên.

 """
# code 
player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]


def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)


def process_bonus(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in player_records:

        name = record[0]

        try:
            matches = record[1]
            mmr = int(record[2])

            bonus = calculate_bonus(
                matches,
                mmr
            )

            print(
                f"{name}: Nhận được {bonus:.1f} RP"
            )

        except IndexError:
            print(
                f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!"
            )
            continue

        except ValueError:
            print(
                f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!"
            )
            continue


process_bonus(player_records)