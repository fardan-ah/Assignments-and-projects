-- Keep a log of any SQL queries you execute as you solve the mystery.

--Description of the crime with id = 295
SELECT * FROM crime_scene_reports
WHERE year = 2021 AND street = 'Humphrey Street' AND day = 28 AND month = 7
--Description gives us the time of the crime i.e 10:15am with three witnesses mentioning about 'bakery'

--Interviews from thre witnesses
SELECT transcript FROM interviews
WHERE id IN (161, 162, 163)
--Witness one: the theif got into the car from bakery parking lot
--Witness two: Earlier in the morning the theif withdrew some cash from an ATM located at Leggett Street
--Witness three: Theif and his collegues were planning to take a fight out of Fiftyville tomorrow i.e 29-7-2021 (flight ticket was purchased by the caller)

--Vehicles that Exited the bakery after 10:15am
SELECT name FROM people
WHERE license_plate IN(
    SELECT license_plate FROM bakery_security_logs
    WHERE year = 2021 AND month = 7 AND day = 28 AND hour = 10 AND minute IN (16, 18)
    AND activity = 'exit'
)
--Suspects as of now ('5P2BI95', '94KL13X', '6P58WS2')
--Vanessa, Barry and Bruce

--People withdrew cash from the ATM at Leggeett Street
SELECT name FROM people
WHERE id IN(
    SELECT person_id FROM bank_accounts
    WHERE account_number IN(
        SELECT account_number FROM atm_transactions
        WHERE year = 2021 AND month = 7 AND day = 28 AND atm_location = 'Leggett Street' AND transaction_type = 'withdraw'
    )
)
--Eight transactions are present at this time

--People who board flight to fiftyville
SELECT name FROM people
WHERE passport_number IN(
    SELECT passport_number FROM passengers
    WHERE flight_id IN(
        SELECT id FROM flights
        WHERE origin_airport_id IN(
            SELECT id FROM airports
            WHERE city = 'Fiftyville'
        )
        AND year = 2021 AND month = 7 AND day = 29
    )
)


-- Thief is Bruce
--His info:
SELECT * FROM people
WHERE name IS 'Bruce'

+--------+-------+----------------+-----------------+---------------+
|   id   | name  |  phone_number  | passport_number | license_plate |
+--------+-------+----------------+-----------------+---------------+
| 686048 | Bruce | (367) 555-5533 | 5773159633      | 94KL13X       |
+--------+-------+----------------+-----------------+---------------+

--The city the thief ESCAPED TO was New York
SELECT city FROM airports
WHERE id IN(
    SELECT destination_airport_id FROM flights
    WHERE id IN(
        SELECT flight_id FROM passengers
        WHERE flight_id IN(
            SELECT id FROM flights
            WHERE origin_airport_id IN(
                SELECT id FROM airports
                WHERE city = 'Fiftyville'
            )
            AND year = 2021 AND month = 7 AND day = 29
            )
        AND passport_number IN(
            SELECT passport_number FROM people
            WHERE name IS 'Bruce'
        )
    )
)


-- Finding the receiver of the call that Bruce made to book flight to new york
SELECT receiver, duration FROM phone_calls
WHERE year = 2021 AND month = 7 AND day = 28
AND caller IN(
    SELECT phone_number FROM people
    WHERE name IS 'Bruce'
)

--Receiver with the least duration was Robin
SELECT name FROM people
WHERE phone_number = '(375) 555-8161'

--
SELECT name FROM people
WHERE passport_number IN(
    SELECT passport_number FROM passengers
    WHERE flight_id IN(
        SELECT destination_airport_id FROM flights
        WHERE id IN(
            SELECT flight_id FROM passengers
            WHERE flight_id IN(
                SELECT id FROM flights
                WHERE origin_airport_id IN(
                    SELECT id FROM airports
                    WHERE city = 'Fiftyville'
                )
                AND year = 2021 AND month = 7 AND day = 29
                )
            AND passport_number IN(
                SELECT passport_number FROM people
                WHERE name IS 'Bruce'
            )
        )
    )
)