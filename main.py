from access_control import compute_access_level, validate_access
from media_engine import play_count_stream

STUDENT_NAME = "Jhonren Traballo"      
SEED_NUM = 6                          
FAVORITE_ARTIST = "IV OF SPADES"            

CONTROL_NUM = max(1, SEED_NUM)

def signal_shutdown(power):
    """Mission 2: Recursive Signal Shutdown Simulation"""
    if power <= 0:
        return 0
    print(f"Current signal strength: {power}")
    return 1 + signal_shutdown(power - 1)

def run_lab():
    print(f"--- TUP ECE Lab 3 Output: {STUDENT_NAME} ---")
    print(f"Artist: {FAVORITE_ARTIST} | Control Number: {CONTROL_NUM}")

    # MISSION 1: Secure Access
    print("\n[Mission 1: Secure Access System]")
    access_lvl = compute_access_level(CONTROL_NUM, FAVORITE_ARTIST)
    threshold = CONTROL_NUM * 5
    decision = validate_access(access_lvl, threshold)
    print(f"Computed Access Level: {access_lvl}")
    print(f"Threshold Applied: {threshold}")
    print(f"Final Authorization Decision: {decision}")

    # MISSION 2: Recursive Signal Shutdown
    print("\n[Mission 2: Recursive Signal Shutdown]")
    initial_power = CONTROL_NUM + len(FAVORITE_ARTIST)
    print(f"Initial Signal Strength: {initial_power}")
    total_calls = signal_shutdown(initial_power)
    print(f"Total Recursive Calls: {total_calls}")

    # MISSION 3: Streaming Media Analytics
    print("\n[Mission 3: Media Analytics Engine]")
    limit = CONTROL_NUM + len(FAVORITE_ARTIST)
    results = play_count_stream(limit)
    print(f"Generated Play Counts (Squared Evens): {results}")
    print(f"Number of Records Processed: {len(results)}")

if __name__ == "__main__":
    run_lab()