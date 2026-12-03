
from sqlalchemy import text

from app.core.database import engine


def main() -> None:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT current_user, current_database()")
        )
        print(result.fetchone())


if __name__ == "__main__":
    main()
