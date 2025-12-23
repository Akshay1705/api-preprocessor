def clean_users(users):
    cleaned = []

    for user in users:
        cleaned.append({
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "city": user["address"]["city"]
        })

    return cleaned
