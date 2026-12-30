def main():
    spacecraft = {"name": "James Webb Space Telescope"}
    # Creating new key value pair without touching dict
    # Case 1 (single key-value)
    spacecraft["distance"] = 0.01
    # Case 2 (multiple key-value)
    spacecraft.update({"distance": 0.01, "orbit": "Sun"})
    print(create_report(spacecraft))


# Ways to access key-value
# Case 1
def create_report(spacecraft):
    return f"""
    ========== REPORT ==========

    Name: {spacecraft["name"]}
    Distance: {spacecraft["distance"]} AU

    ============================
    """


# Ways to access key-value
# Case 2
# Return "Unknown" when not getting any value from the key
def create_report(spacecraft):
    return f"""
    ========== REPORT ==========

    Name: {spacecraft.get("name", "Unknown")}
    Distance: {spacecraft.get("distance", "Unknown")} AU
    Orbit: {spacecraft.get("orbit", "Unknown")}

    ============================
    """


main()
