class Event:
    def __init__(self, event_name, date, time, location):
        self.event_name = event_name
        self.date = date
        self.time = time
        self.location = location
        self.guests = []
        self.vendors = []

    def add_guest(self, guest):
        self.guests.append(guest)

    def add_vendor(self, vendor):
        self.vendors.append(vendor)

    def send_invitations(self):
        for guest in self.guests:
            print(
                f"{guest.name}, you are invited to {self.event_name} on {self.date} at {self.time} in {self.location}.")

    def track_rsvp(self):
        for guest in self.guests:
            print(f"{guest.name}: {guest.rsvp_status}")


class Guest(Event):
    def __init__(self, event_name, date, time, location, name, email, rsvp_status):
        super().__init__(event_name, date, time, location)
        self.name = name
        self.email = email
        self.rsvp_status = rsvp_status
        self.checked_in = False

    def rsvp(self, rsvp_status):
        self.rsvp_status = rsvp_status

    def check_in(self):
        self.checked_in = True
        print(f"{self.name} has checked in.")


class Vendor(Event):
    def __init__(self, event_name, date, time, location, name, service, contact_info):
        super().__init__(event_name, date, time, location)
        self.name = name
        self.service = service
        self.contact_info = contact_info

    def send_invoice(self):
        print(
            f"Invoice sent by {self.name} for {self.service} service at {self.event_name}.")

    def receive_payment(self):
        print(f"{self.name}, you have received payment for your {self.service} service at {self.event_name}")


class Invitation(Event):
    def __init__(self, event_name, date, time, location, guest, invitation_status):
        super().__init__(event_name, date, time, location)
        self.guest = guest
        self.invitation_status = invitation_status

    def send_invitation(self):
        self.invitation_status = "sent"
        print(f"{self.guest.name}, you have been invited to the {self.event_name} event on {self.date} {self.time} at {self.location}.")

    def update_status(self, invitation_status):
        self.invitation_status = invitation_status


event1 = Event("National Tech Conference", "20 July 2026", "10:00 AM", "Abuja")

guest1 = Guest(
    "National Tech Conference",
    "20 July 2026",
    "10:00 AM",
    "Abuja",
    "John",
    "john@gmail.com",
    "Pending"
)

guest2 = Guest(
    "National Tech Conference",
    "20 July 2026",
    "10:00 AM",
    "Abuja",
    "Philip",
    "Philipfood@gmail.com",
    "Pending"
)

vendor1 = Vendor(
    "National Tech Conference",
    "20 July 2026",
    "10:00 AM",
    "Abuja",
    "Party Chops & Events",
    "Catering",
    "08121394442"
)

event1.add_guest(guest1)
event1.add_guest(guest2)
event1.add_vendor(vendor1)


print("\n----- Sending Invitations -----")
event1.send_invitations()


print("\n----- RSVP Status -----")
event1.track_rsvp()


print("\n----- Check In -----")
guest1.check_in()


print("\n----- Vendor -----")
vendor1.send_invoice()
vendor1.receive_payment()

invitation1 = Invitation(
    "National Tech Conference",
    "20 July 2026",
    "10:00 AM",
    "Abuja",
    guest1,
    "Pending"
)

invitation2 = Invitation(
    "National Tech Conference",
    "20 July 2026",
    "10:00 AM",
    "Abuja",
    guest2,
    "Pending"
)

print("\n===== Invitation Status =====")
guest1.rsvp("Accepted")
guest2.rsvp("Declined")


if guest1.rsvp_status == "Accepted":
    invitation1.update_status("Accepted")

if guest2.rsvp_status == "Declined":
    invitation2.update_status("Declined")

print(f"{guest1.name} Invitation Status: {invitation1.invitation_status}")
print(f"{guest2.name} Invitation Status: {invitation2.invitation_status}")
