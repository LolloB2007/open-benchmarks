import csv
import io

def export_confirmed(bookings):
    stream = io.StringIO(newline='')
    writer = csv.writer(stream, lineterminator='\n')
    writer.writerow(['id', 'name', 'start', 'end'])
    for record in sorted(bookings, key=lambda r: r['id']):
        if record['state'] == 'cancelled':
            continue
        writer.writerow([record['id'], record['name'], record['start'], record['end']])
    return stream.getvalue()
