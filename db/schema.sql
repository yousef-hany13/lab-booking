CREATE TABLE IF NOT EXISTS resources (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    kind VARCHAR(30) NOT NULL,
    location VARCHAR(60) NOT NULL,
    description TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS bookings (
    id SERIAL PRIMARY KEY,
    resource_id INT NOT NULL REFERENCES resources(id),
    student_name VARCHAR(100) NOT NULL,
    student_id VARCHAR(20) NOT NULL,
    slot_date DATE NOT NULL,
    slot_time VARCHAR(20) NOT NULL,
    purpose VARCHAR(200) NOT NULL DEFAULT '',
    code VARCHAR(8) NOT NULL,
    status VARCHAR(12) NOT NULL DEFAULT 'confirmed',
    created_at TIMESTAMP NOT NULL DEFAULT now()
);

-- one confirmed booking per resource, date and slot; cancelled ones free the slot
CREATE UNIQUE INDEX IF NOT EXISTS one_booking_per_slot
    ON bookings (resource_id, slot_date, slot_time) WHERE status = 'confirmed';

INSERT INTO resources (name, kind, location, description) VALUES
 ('Lab Bench 1', 'Bench', 'Lab A', 'General electronics bench with power supply'),
 ('Lab Bench 2', 'Bench', 'Lab A', 'General electronics bench with power supply'),
 ('Network Bench', 'Bench', 'Lab B', 'Switches, routers and patch panel'),
 ('Oscilloscope', 'Equipment', 'Lab A', '4-channel digital oscilloscope'),
 ('Function Generator', 'Equipment', 'Lab A', 'Signal generator up to 25 MHz'),
 ('Soldering Station', 'Equipment', 'Lab C', 'Temperature controlled station with fume extractor'),
 ('3D Printer', 'Equipment', 'Lab C', 'FDM printer, PLA only'),
 ('Meeting Room', 'Room', 'Lab B', 'Seats 8, whiteboard and screen')
ON CONFLICT (name) DO NOTHING;

-- accounts and roles (safe to run again on an existing database)
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(40) NOT NULL UNIQUE,
    full_name VARCHAR(100) NOT NULL,
    student_id VARCHAR(20) NOT NULL DEFAULT '',
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(10) NOT NULL DEFAULT 'student' CHECK (role IN ('student','staff','admin')),
    created_at TIMESTAMP NOT NULL DEFAULT now()
);
ALTER TABLE resources ADD COLUMN IF NOT EXISTS active BOOLEAN NOT NULL DEFAULT true;
ALTER TABLE bookings ADD COLUMN IF NOT EXISTS user_id INT REFERENCES users(id);