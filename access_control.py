def audit_log(func):
    """Decorator to log authorization status"""
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper

@audit_log
def validate_access(level, threshold):
    """Compares computed access level against the threshold."""
    if level >= threshold:
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"

def compute_access_level(control_num, artist_name):
    """Logic: CONTROL_NUM * 3 + len(FAVORITE_ARTIST)"""
    return (control_num * 3) + len(artist_name)