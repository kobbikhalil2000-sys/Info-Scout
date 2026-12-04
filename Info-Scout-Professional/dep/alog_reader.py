from datetime import datetime as dt, timedelta
from typing import Any

RESET = "\033[0m"
GREEN = "\033[92m"

def read_file(filepath: str, chunk_size: int) -> tuple[list[str], str]:
    with open(filepath, "rb") as file:
        file.seek(0, 2)
        position: int = file.tell()
        lins: dict[str, dict[str, Any]] = {}
        date_start = dt.now().astimezone()
        stop = False
        error = "None... For now !"

        while position > 0 and (not stop):
            previous_pos: int = position
            position: int = max(0, position - chunk_size)
            file.seek(position)
            size_main: int = previous_pos - position
            raw_chunk: bytes = file.read(size_main)

            if position == 0:
                chunk = raw_chunk
            else:
                newline_dist = raw_chunk.find(b"\n")
                if newline_dist == -1:
                    error = "🖕FUCK YOU🖕, what logs are that long !!"
                    continue
                position += newline_dist + 1
                file.seek(position)
                chunk: bytes = file.read(len(raw_chunk) - (newline_dist + 1))

            lines: list[bytes] = chunk.splitlines()
            for line in reversed(lines):
                line = line.decode("utf-8")
                line_date = line[1:25]

                try:
                    date = dt.fromisoformat(line_date)
                    order: timedelta = date_start - date
                except ValueError:
                    print("wierd line")
                    continue

                if order > timedelta(7):
                    stop = True
                    break

                if timedelta(0) <= order < timedelta(days=7):
                    lins[line] = {"order": order}

        ordered_lins = sorted(lins, key=lambda line: lins[line]["order"], reverse=True)
        return ordered_lins, error