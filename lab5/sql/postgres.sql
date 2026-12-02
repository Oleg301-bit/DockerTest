CREATE TABLE IF NOT EXISTS student_record (
  id SERIAL PRIMARY KEY,
  full_name VARCHAR(255) NOT NULL,
  group_code VARCHAR(64) NOT NULL
);

INSERT INTO student_record (full_name, group_code)
VALUES ('Maslakov Oleg', '6.F2.25-pi-c2');
