-- Keep a log of any SQL queries you execute as you solve the mystery.

--Description of the crime with id = 295
SELECT * FROM crime_scene_reports
WHERE year = 2021 AND street = 'Humphrey Street' AND day = 28 AND month = 7
--Description gives us the time of the crime i.e 10:15am with three witnesses mentioning about 'bakery'

--Vehicles that entered and exited the bakery around 10am
SELECT license_plate, activity FROM bakery_security_logs
WHERE year = 2021 AND month = 7 AND day = 28 AND hour = 10 OR hour = 11
AND license_plate IN(
    SELECT license_plate FROM bakery_security_logs
    WHERE activity = 'entrance' AND activity = 'exit'
)
--Theft of the CS50 duck took place at 10:15am at the Humphrey Street bakery.
 --Interviews were conducted today with three witnesses who were present at the time –
 --each of their interview transcripts mentions the bakery.