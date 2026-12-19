def percent_decode(value: str) -> str:
    result = bytearray()
    i = 0

    while i < len(value):
        char = value[i]

        if char == '+':
            result.append(ord(' '))# adds ascii value 32 acting as space to result
            i += 1

        elif char == '%':
            if i + 2 >= len(value):
                raise ValueError(f"Incomplete percent encoding: {value[i:]}")

            hex_value = value[i + 1:i + 3]

            try:
                result.append(int(hex_value, 16))
            except ValueError:
                raise ValueError(
                    f"Invalid percent encoding: %{hex_value}"
                )

            i += 3

        else:
            result.extend(char.encode("utf-8"))
            i += 1

    try:
        return result.decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError(f"Invalid UTF-8 encoding: {value}")
    
def parse_query(query_string: str) -> dict:
    query_params = {}

    if not query_string:
        return query_params

    for pair in query_string.split("&"):
        if not pair:
            continue

        i = pair.find("=")

        if i == -1:
            key = pair
            value = ""
        else:
            key = pair[:i]
            value = pair[i + 1:]

        key = percent_decode(key)
        value = percent_decode(value)

        if not key:
            raise ValueError(f"Empty key in query pair: {pair}")

        if key not in query_params:
            query_params[key] = value

        elif isinstance(query_params[key], list):
            query_params[key].append(value)

        else:
            query_params[key] = [query_params[key], value]

    return query_params
