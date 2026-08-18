# Hostel Management System

A Tkinter desktop app for managing a hostel: student registration and bed
allotment, room creation, in/out time logging, visitor entries, leave
applications and reports. Records are stored in plain comma separated text
files next to the app.

## Layout

| Path | Purpose |
| --- | --- |
| `app.py` | Tkinter UI, wired to the `hostel` package |
| `hostel/storage.py` | Record file locations, creation, reads and writes |
| `hostel/records.py` | Comma separated line splitting and formatting |
| `hostel/rooms.py` | Room records, bed labels, vacancies, bed allotment |
| `hostel/students.py` | Student records, lookups and room wise listing |
| `hostel/timelog.py` | Out time records and in time closing |
| `hostel/visitors.py` | Visitor records |
| `hostel/leave.py` | Leave applications |
| `hostel/auth.py` | Warden login check |
| `hostel/timeutil.py` | `HH:MM,YYYY-MM-DD` timestamps |

The `hostel` package holds all record parsing and file handling and imports no
GUI code, so it can be unit tested without a display.

## Running

```bash
python app.py
```

The record files (`student_info.txt`, `room_info_boys.txt`, ...) are created on
first start in the working directory.

## Record formats

```
student_info.txt          contact,name,father,mother,dob,email,workplace,vehicle,HH:MM,YYYY-MM-DD,bed,room,
room_info_<gender>.txt    room,bed1,bed2,bed3,occupied_since,
inouttime.txt             id,purpose,HH:MM,YYYY-MM-DD,intime,remark
visitor_info.txt          student,name,contact,reason,address,HH:MM,YYYY-MM-DD,
leave_applications.txt    id,name,room,mobile,reason,HH:MM,YYYY-MM-DD,return_date,
```

A timestamp contains a comma, so it always spans two fields. In a room record a
bed field holds its own label (`B1`/`G1`/`O1` ...) while free, and the occupant
hostel id once allotted; `inouttime.txt` uses the `OUTTIME`/`REMARK`
placeholders until the student returns.

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest --cov=hostel
```
