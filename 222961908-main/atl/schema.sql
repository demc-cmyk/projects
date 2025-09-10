CREATE TABLE IF NOT EXISTS"passengers"(
    "id" INT,
    "first_name" TEXT,
    "last_name" TEXT,
    "age" INT,
    PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "check_in"(
    "passenger_id" INT,
    "date_check" TEXT,
    "hour_check" TEXT,
    "flight_id" INT,
    FOREIGN KEY("passenger_id") REFERENCES "passengers""id",
    FOREIGN KEY ("flight_id") REFERENCES "flights""id"
);

CREATE TABLE IF NOT EXISTS "flights"(
    "id" INT,
    "airline_id" INT
    "depart_from" TEXT,
    "heading_to" TEXT,
    "date_departure" TEXT,
    "hour_departure" TEXT,
    "date_arrival" TEXT,
    "hour_arrival" TEXT,
    PRIMARY KEY("id"),
    FOREIGN KEY("airline_id") REFERENCES "airlines""id"
);

CREATE TABLE IF NOT EXISTS "airlines"(
    "id" INT,
    "name" TEXT UNIQUE,
    "concourse" TEXT CHECK("concourse" IN ('A','B','C','D','E','F','T')),
    PRIMARY KEY("id")
)
