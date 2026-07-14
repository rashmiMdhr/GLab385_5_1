from datetime import datetime
import pytz

def convert_timezone(dt, from_tz, to_tz):

    from_tz = pytz.timezone(from_tz)
    to_tz = pytz.timezone(to_tz)

    dt = dt.replace(tzinfo=from_tz)
    print('from tz:', dt)

    dt = dt.astimezone(to_tz)
    print('to tz:', dt)

    return dt

dt = datetime.now()

from_tz = 'Asia/Kathmandu'
to_tz = 'America/New_York'
converted_dt = convert_timezone(dt, from_tz, to_tz)
print(converted_dt)