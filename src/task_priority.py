def priority_score(urgency, impact):
    if not isinstance(urgency, int) or not isinstance(impact, int):
        raise TypeError("urgency and impact must be integers")
    if not 1 <= urgency <= 5 or not 1 <= impact <= 5:
        raise ValueError("urgency and impact must be between 1 and 5")
    return urgency * impact

if __name__ == "__main__":
    print("Example task priority:", priority_score(4, 3))
