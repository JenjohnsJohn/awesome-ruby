def limit(settings):
    return settings.get("limit", 20)


if __name__ == "__main__":
    assert limit({}) == 20
    assert limit({"limit": None}) is None
    assert limit({"limit": False}) is False
    print("All examples passed")
