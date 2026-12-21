from datetime import datetime

def available(start, end, bookings):
    start, end = datetime.fromisoformat(start), datetime.fromisoformat(end)
    if not end > start:
        raise ValueError('end must follow start')
    for booking in bookings:
        if booking['state'] != 'confirmed':
            continue
        left = datetime.fromisoformat(booking['start'])
        right = datetime.fromisoformat(booking['end'])
        if start <= right and left <= end:
            return False
    return True
