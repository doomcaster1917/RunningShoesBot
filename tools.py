from aiogram.types import BufferedInputFile
import pandas as pd
import io

async def data_to_xls_converter(came_users=None, left_users=None):
    if came_users:
        data = [
            {
                "User ID": user.user_id,
                "Username": user.username or "нет",
                "Full Name": user.full_name or "нет",
                "Date Join": user.date_join.strftime('%d-%m-%Y %H:%M') if user.date_join else "нет"
            }
            for user in came_users
        ]
    elif left_users:
        data = [
            {
                "User ID": obj.user.user_id,
                "Username": obj.user.username or "нет",
                "Full Name": obj.user.full_name or "нет",
                "Date Join": obj.user.date_join.strftime('%d-%m-%Y %H:%M') if obj.user.date_join else "нет",
                "Date Left": obj.date_left
            }
            for obj in left_users
        ]

    # Создаём DataFrame
    df = pd.DataFrame(data)

    # Сохраняем DataFrame в Excel в памяти
    excel_buffer = io.BytesIO()
    df.to_excel(excel_buffer, index=False, sheet_name="Active Users")
    excel_buffer.seek(0)

    # Отправляем Excel-файл
    file = BufferedInputFile(
        file=excel_buffer.read(),
        filename="users.xlsx"
    )

    return file