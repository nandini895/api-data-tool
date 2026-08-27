def clean_data(data):

    cleaned_data = []

    for user in data:
        cleaned_user = {
            "id": user["id"],
            "name": user["name"],
            "username": user["username"],
            "email": user["email"]
        }

        cleaned_data.append(cleaned_user)

    return cleaned_data