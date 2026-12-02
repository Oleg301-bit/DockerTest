SET NAMES utf8mb4;

CREATE TABLE IF NOT EXISTS student_record (
  id INT PRIMARY KEY AUTO_INCREMENT,
  full_name VARCHAR(255) NOT NULL,
  group_code VARCHAR(64) NOT NULL
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

INSERT INTO student_record (full_name, group_code)
VALUES ('Maslakov Oleg', '6.F2.25-pi-c2');
