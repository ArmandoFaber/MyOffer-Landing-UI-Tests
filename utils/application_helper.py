from db.connection import get_connection


def delete_application_by_phone(phone):
    phone_tail = str(phone)

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                DELETE FROM applications
                WHERE client_phone::text LIKE %s
                """,
                (f"%{phone_tail}",)
            )