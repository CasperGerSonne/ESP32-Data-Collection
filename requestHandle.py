def get_paramsOf_Request(request):
    try:
        first_line = request.split("\\r\\n")[0]
        path = first_line.split(" ")[1]

        if "?" not in path:
            return {}

        query_string = path.split("?")[1]
        pairs = query_string.split("&")

        params = {}
        for pair in pairs:
            if "=" in pair:
                key, value = pair.split("=")
                params[key] = value

        return params
    except:
        return {}