# Performer Management: Core Component
### Purpose Description
This component serves as the central store
for all performer data within the system. Its
accuracy is critical to the wider system as it
is consumed by the Performance Scheduling integration component.

### Features / Functionality
Users must be able to add, view, update, and delete
performer record

### Data Requirements
Each performer record must store a name,
genre, and contact details as a minimum


# Performance Scheduling: Composite Component
### Purpose Description
Integrates Performer Management and
Stage Management to produce and man-
age the festival’s performance schedule.
Schedule data is consumed downstream
by Ticket Sales.

### Features / Functionality
Users must be able to assign performers to stages
and time slots, view the full schedule, and detect
scheduling conflicts such as double-bookings.

### Data Requirements
Requires name and genre from Performer
Management. Requires stage name, capacity,
and location from Stage Management. Must
store performer-to-stage assignment data.
