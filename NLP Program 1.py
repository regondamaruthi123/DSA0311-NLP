text = "Appointment on 12-08-2025 at 10:30, contact 9876543210"

# Find date
for i in range(len(text)-9):
    p = text[i:i+10]
    if p[2]=="-" and p[5]=="-" and p[:2].isdigit() and p[3:5].isdigit() and p[6:].isdigit():
        print("Date:", p)
        break

# Find time
for i in range(len(text)-4):
    p = text[i:i+5]
    if p[2]==":" and p[:2].isdigit() and p[3:].isdigit():
        print("Time:", p)
        break

# Find phone number
for w in text.split():
    if w.isdigit() and len(w)==10:
        print("Phone:", w)
        break
