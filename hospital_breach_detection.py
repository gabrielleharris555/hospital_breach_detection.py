# HOSPITAL PATIENT DATA BREACH DETECTION SYSTEM

# Simulated hospital login records

login_records = [
    {
        "employee": "EMP001",
        "role": "Doctor",
        "failed_attempts": 0,
        "unusual_location": False,
        "after_hours": False,
        "unauthorized_access": False
    },
    {
        "employee": "EMP002",
        "role": "Nurse",
        "failed_attempts": 5,
        "unusual_location": True,
        "after_hours": True,
        "unauthorized_access": True
    },
    {
        "employee": "EMP003",
        "role": "Receptionist",
        "failed_attempts": 1,
        "unusual_location": False,
        "after_hours": False,
        "unauthorized_access": False
    },
    {
        "employee": "EMP004",
        "role": "Administrator",
        "failed_attempts": 4,
        "unusual_location": True,
        "after_hours": False,
        "unauthorized_access": False
    },
    {
        "employee": "EMP005",
        "role": "Nurse",
        "failed_attempts": 7,
        "unusual_location": True,
        "after_hours": True,
        "unauthorized_access": True
    },
    {
        "employee": "EMP006",
        "role": "Doctor",
        "failed_attempts": 0,
        "unusual_location": False,
        "after_hours": True,
        "unauthorized_access": False
    },
    {
        "employee": "EMP007",
        "role": "Billing",
        "failed_attempts": 2,
        "unusual_location": False,
        "after_hours": False,
        "unauthorized_access": False
    },
    {
        "employee": "EMP008",
        "role": "Receptionist",
        "failed_attempts": 6,
        "unusual_location": True,
        "after_hours": True,
        "unauthorized_access": True
    }
]

print("Hospital database loaded successfully!")
print("Total login records:", len(login_records))

# SECURITY RISK ASSESSMENT FUNCTION

def assess_security_risk(record):

    score = 0
    alerts = []

    if record["failed_attempts"] >= 5:
        score += 25
        alerts.append("Multiple failed login attempts")

    if record["unusual_location"]:
        score += 25
        alerts.append("Unusual login location")

    if record["after_hours"]:
        score += 15
        alerts.append("After-hours login")

    if record["unauthorized_access"]:
        score += 35
        alerts.append("Unauthorized patient record access")

    if score >= 60:
        risk_level = "HIGH RISK"

    elif score >= 25:
        risk_level = "REVIEW"

    else:
        risk_level = "NORMAL"

    return score, risk_level, alerts
    
    # HOSPITAL SECURITY MONITORING

total_employees = 0
high_risk = 0
review = 0
normal = 0

print("\nHOSPITAL CYBERSECURITY MONITORING")
print("=" * 50)

for record in login_records:

    employee = record["employee"]
    role = record["role"]

    score, risk_level, alerts = assess_security_risk(record)

    total_employees += 1

    print("\nEmployee:", employee)
    print("Role:", role)
    print("Security Risk Score:", score)
    print("Risk Classification:", risk_level)

    if alerts:
        print("Security Alerts:")

        for alert in alerts:
            print("-", alert)

    else:
        print("Security Alerts: None")

    if risk_level == "HIGH RISK":
        high_risk += 1

    elif risk_level == "REVIEW":
        review += 1

    else:
        normal += 1
        
        # EXECUTIVE SECURITY REPORT

print("\n" + "=" * 50)
print("HOSPITAL CYBERSECURITY EXECUTIVE REPORT")
print("=" * 50)

print("Total Login Records:", total_employees)

print("High-Risk Activities:", high_risk)

print("Activities Requiring Review:", review)

print("Normal Activities:", normal)

print("Total Suspicious Activities:", high_risk + review)

print("\nSecurity Monitoring Status:")

if high_risk > 0:
    print("WARNING: High-risk activity detected!")

elif review > 0:
    print("NOTICE: Activities require investigation.")

else:
    print("All monitored activities appear normal.")

print("\nEnd of Security Report.")

# AUTOMATED SYSTEM TESTS

assert assess_security_risk(login_records[0])[0] == 0

assert assess_security_risk(login_records[1])[0] == 100

assert high_risk == 3

assert review == 1

assert normal == 4

print("\nAll security system tests passed!")
